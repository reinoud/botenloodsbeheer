"""Beheerders: uitnodigen, inlogmethode instellen en inloggen (ADR-001), gebruikers beheren met
hun rol (BLB-023, BLB-050; ADR-015) en de eigen inlogmethodes toevoegen of intrekken (BLB-038).
In de interface heten ze gebruikers; model, tabel en logacties houden de naam beheerder."""

import hashlib
import hmac
import re
import secrets
import time
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta
from urllib.parse import urlsplit

import pyotp
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError
from cryptography.fernet import Fernet
from flask import current_app
from sqlalchemy import delete, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import IntegrityError
from webauthn import (
    generate_authentication_options,
    generate_registration_options,
    options_to_json,
    verify_authentication_response,
    verify_registration_response,
)
from webauthn.helpers import base64url_to_bytes
from webauthn.helpers.exceptions import WebAuthnException
from webauthn.helpers.structs import (
    AuthenticatorSelectionCriteria,
    PublicKeyCredentialDescriptor,
    ResidentKeyRequirement,
    UserVerificationRequirement,
)

from app import INT_MAX
from app.domein import SYSTEEM, Actor, Regelfout, leden, log, tokens
from app.models import Beheerder, GebruikteChallenge, Lid, Passkey, Token, Uitnodiging, db

ROLLEN = ("beheerder", "kijker")
UITNODIGING_GELDIG = timedelta(hours=24)
MAX_POGINGEN = 5
VERGRENDELTIJD = timedelta(minutes=15)
GEBRUIKERSNAAM = re.compile(r"[a-z0-9._-]{2,50}")

_hasher = PasswordHasher()
# Bij een onbekende gebruikersnaam rekenen we deze hash door, zodat de duur niets verraadt.
_DUMMY_HASH = _hasher.hash(secrets.token_urlsafe(16))


def _nu():
    return datetime.now(UTC)


def _hash_code(code):
    return hashlib.sha256(code.encode()).hexdigest()


def _fernet():
    return Fernet(current_app.config["TOTP_SLEUTEL"])


def _rp():
    """(rp_id, origin) voor WebAuthn."""
    basis = urlsplit(current_app.config["BASIS_URL"])
    return current_app.config["WEBAUTHN_RP_ID"], f"{basis.scheme}://{basis.netloc}"


# Uitnodigen


def _lid(lid_id):
    """Het lid met dit id, vers uit de database, of een Regelfout."""
    lid = db.session.get(Lid, lid_id, populate_existing=True) if 0 < lid_id <= INT_MAX else None
    if lid is None:
        db.session.rollback()
        raise Regelfout("Dit lid bestaat niet.")
    return lid


def _lidverwijzing(lid_id):
    return lid_id and f"lid:{lid_id}"


# Teksten van BV-96: koppelen, en kijker maken (README blok-6, Koppeling aan een lid)
OUD_KOPPELEN = ("{naam} is niet aan {lid} gekoppeld: dat lid is oud-lid. Een kijker kan niet aan een oud-lid "
                "worden gekoppeld. Kies een ander lid of maak het account eerst beheerder.")
OUD_KIJKER = ("{naam} is niet kijker gemaakt: het gekoppelde lid is oud-lid. Een kijker met een oud-lid "
              "verwijdert de nachtelijke opschoning. Maak eerst de koppeling los of laat het account beheerder.")


def _kijker_niet_aan_oud_lid(rol, lid, tekst, naam):
    """Besluit 7 (#353): een kijker hoort niet bij een oud-lid, want de opschoning verwijdert hem. Een
    beheerder mag wel; de status meldt hem."""
    if rol == "kijker" and lid is not None and leden.is_oud_lid(lid):
        db.session.rollback()
        raise Regelfout(tekst.format(naam=naam, lid=lid.naam))


@contextmanager
def _lid_bestaat():
    """Het lid kan tussen controle en opslaan zijn opgeschoond: de foreign key vangt dat."""
    try:
        yield
    except IntegrityError as fout:
        db.session.rollback()
        if getattr(fout.orig.diag, "constraint_name", None) != "beheerder_lid_id_fkey":
            raise
        raise Regelfout("Dit lid bestaat niet meer.") from None


def uitnodigen(gebruikersnaam, rol, actor):
    """Maakt een account met deze rol zonder inlogmethode en geeft de eenmalige code terug. Het lid
    koppel je daarna met lid_koppelen (#353, BV-96)."""
    if rol not in ROLLEN:
        raise Regelfout("Kies een rol: beheerder of kijker.")
    if not GEBRUIKERSNAAM.fullmatch(gebruikersnaam):
        raise Regelfout("Gebruikersnaam: 2 tot 50 tekens, alleen a-z, cijfers, punt, - en _.")
    if db.session.scalar(select(Beheerder).where(Beheerder.gebruikersnaam == gebruikersnaam)):
        raise Regelfout("Deze gebruikersnaam bestaat al.")
    beheerder = Beheerder(naam=gebruikersnaam, gebruikersnaam=gebruikersnaam, rol=rol)
    db.session.add(beheerder)
    db.session.flush()
    code, verloopt_op = _nieuwe_uitnodiging(beheerder)
    log.schrijf(actor, "beheerder.uitgenodigd", [f"beheerder:{beheerder.id}"],
                {"gebruikersnaam": gebruikersnaam, "rol": rol,
                 "geldig_tot": verloopt_op.isoformat(timespec="minutes")})
    db.session.commit()
    return code


def _nieuwe_uitnodiging(beheerder):
    """Eenmalige code; de database bewaart alleen de hash. Geeft (code, verloopt_op)."""
    code = secrets.token_urlsafe(32)
    verloopt_op = _nu() + UITNODIGING_GELDIG
    db.session.add(
        Uitnodiging(beheerder_id=beheerder.id, code_hash=_hash_code(code), verloopt_op=verloopt_op)
    )
    return code, verloopt_op


def uitnodiging(code, vergrendelen=False):
    """Geeft een geldige, ongebruikte uitnodiging, of een Regelfout."""
    q = select(Uitnodiging).where(Uitnodiging.code_hash == _hash_code(code))
    if vergrendelen:
        q = q.with_for_update()
    u = db.session.scalar(q)
    if not u or u.gebruikt_op or u.verloopt_op <= _nu() or not u.beheerder.actief:
        raise Regelfout("Deze link is ongeldig, verlopen of al gebruikt.")
    return u


# Wachtwoord en TOTP


def controleer_wachtwoord(beheerder, wachtwoord):
    if not 12 <= len(wachtwoord) <= 128:
        raise Regelfout("Het wachtwoord moet 12 tot 128 tekens lang zijn.")
    if wachtwoord.casefold() in {beheerder.gebruikersnaam.casefold(), beheerder.naam.casefold()}:
        raise Regelfout("Het wachtwoord mag niet gelijk zijn aan de gebruikersnaam of naam.")


def nieuw_totp_geheim():
    return pyotp.random_base32()


def totp_uri(geheim, gebruikersnaam):
    return pyotp.TOTP(geheim).provisioning_uri(name=gebruikersnaam, issuer_name="Botenloods")


def totp_stap(geheim, code, laatste_stap):
    """Tijdstap waarbij de code hoort (een stap marge), of None. Een stap wordt maar één keer
    geaccepteerd: alleen stappen na de laatst gebruikte tellen. Alleen zes ASCII-cijfers
    worden vergeleken; compare_digest weigert andere tekens met een TypeError (#3)."""
    code = code.strip()
    if not re.fullmatch(r"\d{6}", code, re.ASCII):
        return None
    totp = pyotp.TOTP(geheim)
    nu = int(time.time()) // totp.interval
    for stap in (nu - 1, nu, nu + 1):
        if laatste_stap is not None and stap <= laatste_stap:
            continue
        if hmac.compare_digest(totp.at(stap * totp.interval), code):
            return stap
    return None


def wachtwoord_instellen(code, wachtwoord, totp_geheim, totp_code):
    """Activeert wachtwoord en TOTP via een uitnodiging, pas na één juiste TOTP-code."""
    u = uitnodiging(code, vergrendelen=True)
    beheerder = u.beheerder
    controleer_wachtwoord(beheerder, wachtwoord)
    stap = totp_stap(totp_geheim, totp_code, None)
    if stap is None:
        raise Regelfout("De code uit de authenticator-app klopt niet. Probeer het opnieuw.")
    u.gebruikt_op = _nu()
    beheerder.wachtwoordhash = _hasher.hash(wachtwoord)
    beheerder.totp_geheim = _fernet().encrypt(totp_geheim.encode())
    beheerder.laatste_totp_stap = stap
    log.schrijf(Actor.van(beheerder), "beheerder.methode_ingesteld",
                [f"beheerder:{beheerder.id}"], {"methode": "wachtwoord en TOTP"})
    db.session.commit()
    return beheerder


def _vergrendeld(beheerder):
    return beheerder.geblokkeerd_tot is not None and beheerder.geblokkeerd_tot > _nu()


def _mislukt(beheerder):
    beheerder.mislukte_pogingen += 1
    if beheerder.mislukte_pogingen >= MAX_POGINGEN:
        beheerder.mislukte_pogingen = 0
        beheerder.geblokkeerd_tot = _nu() + VERGRENDELTIJD
        log.schrijf(SYSTEEM, "beheerder.vergrendeld", [f"beheerder:{beheerder.id}"],
                    {"minuten": int(VERGRENDELTIJD.total_seconds() // 60)})
    db.session.commit()


def wachtwoord_controleren(gebruikersnaam, wachtwoord):
    """Stap 1 van inloggen met wachtwoord. Geeft de beheerder als het wachtwoord klopt;
    de teller gaat pas terug naar nul na een juiste TOTP-code."""
    beheerder = db.session.scalar(
        select(Beheerder).where(Beheerder.gebruikersnaam == gebruikersnaam).with_for_update()
    )
    hash_ = beheerder.wachtwoordhash if beheerder and beheerder.wachtwoordhash else _DUMMY_HASH
    try:
        juist = _hasher.verify(hash_, wachtwoord)
    except (VerificationError, InvalidHashError):
        juist = False
    if not beheerder or not beheerder.wachtwoordhash or not beheerder.actief:
        db.session.rollback()
        return None
    if _vergrendeld(beheerder):
        db.session.rollback()
        return None
    if not juist:
        _mislukt(beheerder)
        return None
    if _hasher.check_needs_rehash(beheerder.wachtwoordhash):
        beheerder.wachtwoordhash = _hasher.hash(wachtwoord)
    db.session.commit()
    return beheerder


def totp_controleren(beheerder_id, code):
    """Stap 2 van inloggen met wachtwoord."""
    beheerder = db.session.get(Beheerder, beheerder_id, with_for_update=True)
    if not beheerder or not beheerder.actief or not beheerder.totp_geheim:
        db.session.rollback()
        return None
    if _vergrendeld(beheerder):
        db.session.rollback()
        return None
    geheim = _fernet().decrypt(beheerder.totp_geheim).decode()
    stap = totp_stap(geheim, code, beheerder.laatste_totp_stap)
    if stap is None:
        _mislukt(beheerder)
        return None
    beheerder.laatste_totp_stap = stap
    beheerder.mislukte_pogingen = 0
    log.schrijf(Actor.van(beheerder), "beheerder.ingelogd", [f"beheerder:{beheerder.id}"],
                {"methode": "wachtwoord en TOTP"})
    db.session.commit()
    return beheerder


# Passkeys


def passkey_registratieopties(code):
    """(options-JSON, challenge) voor het registreren van een passkey via een uitnodiging."""
    return registratieopties(uitnodiging(code).beheerder)


def registratieopties(beheerder):
    """(options-JSON, challenge) voor een nieuwe passkey van deze beheerder."""
    rp_id, _ = _rp()
    opties = generate_registration_options(
        rp_id=rp_id,
        rp_name="Botenloods",
        user_name=beheerder.gebruikersnaam,
        user_id=str(beheerder.id).encode(),
        authenticator_selection=AuthenticatorSelectionCriteria(
            resident_key=ResidentKeyRequirement.REQUIRED,
            user_verification=UserVerificationRequirement.REQUIRED,
        ),
        exclude_credentials=[
            PublicKeyCredentialDescriptor(id=p.credential_id) for p in beheerder.passkeys
        ],
    )
    return options_to_json(opties), opties.challenge


def _passkey_toevoegen(beheerder, credential, challenge, naam):
    """Controleert de registratie en voegt de passkey toe aan de sessie; de aanroeper logt en
    commit."""
    rp_id, origin = _rp()
    try:
        r = verify_registration_response(
            credential=credential,
            expected_challenge=challenge,
            expected_rp_id=rp_id,
            expected_origin=origin,
            require_user_verification=True,
        )
    except WebAuthnException:
        db.session.rollback()
        raise Regelfout("De passkey kon niet worden geregistreerd. Probeer het opnieuw.") from None
    db.session.add(
        Passkey(
            beheerder_id=beheerder.id,
            credential_id=r.credential_id,
            publieke_sleutel=r.credential_public_key,
            teller=r.sign_count,
            naam=naam[:100],
        )
    )


def passkey_registreren(code, credential, challenge, naam="Passkey"):
    u = uitnodiging(code, vergrendelen=True)
    beheerder = u.beheerder
    _passkey_toevoegen(beheerder, credential, challenge, naam)
    u.gebruikt_op = _nu()
    log.schrijf(Actor.van(beheerder), "beheerder.methode_ingesteld",
                [f"beheerder:{beheerder.id}"], {"methode": "passkey", "naam": naam[:100]})
    db.session.commit()
    return beheerder


def challenge_gebruiken(challenge, geldig):
    """Legt een WebAuthn-challenge vast en commit; False als hij al gebruikt is (#523). De
    aanroeper weigert een challenge ouder dan geldig seconden, dus oudere rijen kunnen weg."""
    nu = _nu()
    db.session.execute(delete(GebruikteChallenge).where(
        GebruikteChallenge.gebruikt_op < nu - timedelta(seconds=geldig)))
    nieuw = db.session.scalar(insert(GebruikteChallenge).values(challenge=challenge, gebruikt_op=nu)
                              .on_conflict_do_nothing().returning(GebruikteChallenge.challenge))
    db.session.commit()
    return nieuw is not None


def passkey_inlogopties():
    rp_id, _ = _rp()
    opties = generate_authentication_options(
        rp_id=rp_id, user_verification=UserVerificationRequirement.REQUIRED
    )
    return options_to_json(opties), opties.challenge


def passkey_inloggen(credential, challenge):
    """Geeft de beheerder bij een geldige assertion, anders None. De wachtwoordteller
    speelt hier geen rol, zodat een vergrendeling een passkeygebruiker niet buitensluit."""
    try:
        credential_id = base64url_to_bytes(credential["rawId"])
    except (KeyError, TypeError, ValueError):
        return None
    passkey = db.session.scalar(
        select(Passkey).where(Passkey.credential_id == credential_id).with_for_update()
    )
    if not passkey or not passkey.beheerder.actief:
        db.session.rollback()
        return None
    rp_id, origin = _rp()
    try:
        r = verify_authentication_response(
            credential=credential,
            expected_challenge=challenge,
            expected_rp_id=rp_id,
            expected_origin=origin,
            credential_public_key=passkey.publieke_sleutel,
            credential_current_sign_count=passkey.teller,
            require_user_verification=True,
        )
    except WebAuthnException:
        db.session.rollback()
        return None
    passkey.teller = r.new_sign_count
    passkey.laatst_gebruikt_op = _nu()
    beheerder = passkey.beheerder
    log.schrijf(Actor.van(beheerder), "beheerder.ingelogd", [f"beheerder:{beheerder.id}"],
                {"methode": "passkey"})
    db.session.commit()
    return beheerder


# Sessie


def uitloggen(beheerder):
    """Hoogt de sessieversie op, zodat ook een gekopieerde sessiecookie ongeldig wordt."""
    beheerder.sessieversie += 1
    log.schrijf(Actor.van(beheerder), "beheerder.uitgelogd", [f"beheerder:{beheerder.id}"])
    db.session.commit()


# Gebruikers beheren (BLB-023, BLB-050). Een beheerder wijzigt alles; een kijker wijzigt hier niets.


def account(beheerder_id):
    """Het account met dit id, of een Regelfout."""
    b = db.session.get(Beheerder, beheerder_id) if 0 < beheerder_id <= INT_MAX else None
    if b is None:
        raise Regelfout("Deze gebruiker bestaat niet.")
    return b


def alle():
    return db.session.scalars(select(Beheerder).order_by(Beheerder.gebruikersnaam)).all()


def _vergrendelen(beheerder_id, actor):
    """Vergrendelt alle actieve accounts en het doel (ADR-015) en controleert dat de actor nog een
    actieve beheerder is. Geeft (actieve accounts op id, doel). Onder dit slot blijft er een actieve
    beheerder over, ook als twee beheerders elkaar tegelijk kijker maken of blokkeren. populate_existing:
    laad_beheerder heeft het account van de actor al zonder slot geladen."""
    actief = {b.id: b for b in db.session.scalars(
        select(Beheerder).where(Beheerder.actief).order_by(Beheerder.id).with_for_update()
        .execution_options(populate_existing=True))}
    doel = actief.get(beheerder_id) or db.session.get(Beheerder, beheerder_id, with_for_update=True,
                                                     populate_existing=True)
    if actor.id not in actief:
        db.session.rollback()
        raise Regelfout("Je account is niet meer actief.")
    if actief[actor.id].rol != "beheerder":
        db.session.rollback()
        raise Regelfout("Alleen een beheerder wijzigt gebruikers.")
    if doel is None:
        db.session.rollback()
        raise Regelfout("Deze gebruiker bestaat niet.")
    return actief, doel


def _ander_account(beheerder_id, actor, wat):
    """Als _vergrendelen, en het doel is niet het eigen account."""
    _, doel = _vergrendelen(beheerder_id, actor)
    if doel.id == actor.id:
        db.session.rollback()
        raise Regelfout(f"Je kunt je eigen account niet {wat}. Zo blijft er altijd een actieve "
                        "beheerder; vraag een andere beheerder.")
    return doel


def rol_wijzigen(beheerder_id, rol, actor):
    """Zet een account naar beheerder of kijker, ook het eigen account, zolang er een actieve
    beheerder met een inlogmethode overblijft. Wordt iemand kijker, dan trekt dezelfde transactie zijn persoonlijke tokens
    in; terug naar beheerder brengt ze niet terug. Sessies blijven: de rol geldt vanaf het volgende
    verzoek (ADR-015). Zonder verschil geen logregel. Geeft de gebruikersnaam."""
    if rol not in ROLLEN:
        raise Regelfout("Kies een rol: beheerder of kijker.")
    actief, doel = _vergrendelen(beheerder_id, actor)
    naam = doel.gebruikersnaam
    if doel.rol == rol:
        db.session.rollback()
        return naam
    if rol == "kijker" and doel.lid_id is not None:
        _kijker_niet_aan_oud_lid(rol, _lid(doel.lid_id), OUD_KIJKER, naam)
    # Wie zijn uitnodiging nog niet gebruikte, kan niet inloggen en telt niet mee (#348).
    if rol == "kijker" and not any(b.rol == "beheerder" and b.id != doel.id and (b.wachtwoordhash or b.passkeys)
                                   for b in actief.values()):
        db.session.rollback()
        raise Regelfout(f"Er blijft geen beheerder over die kan inloggen. De rol van {doel.gebruikersnaam} is "
                        "niet gewijzigd.")
    oud, doel.rol = doel.rol, rol
    log.schrijf(actor, "beheerder.rol_gewijzigd", [f"beheerder:{doel.id}"],
                {"gebruikersnaam": doel.gebruikersnaam, "rol": [oud, rol]})
    if rol == "kijker":
        tokens.intrekken_van(doel.id, actor)
    db.session.commit()
    return naam


def lid_koppelen(beheerder_id, lid_id, actor):
    """Koppelt een account aan een lid, of maakt het los met lid_id None (#353). Zelfde slot als
    rol_wijzigen, dus samen maken ze geen kijker aan een oud-lid. Zonder verschil geen logregel.
    Geeft de gebruikersnaam."""
    _, doel = _vergrendelen(beheerder_id, actor)
    naam = doel.gebruikersnaam
    lid = None if lid_id is None else _lid(lid_id)
    _kijker_niet_aan_oud_lid(doel.rol, lid, OUD_KOPPELEN, naam)
    if doel.lid_id == lid_id:
        db.session.rollback()
        return naam
    oud, doel.lid_id = doel.lid_id, lid_id
    log.schrijf(actor, "beheerder.lid_gewijzigd",
                [f"beheerder:{doel.id}", *(_lidverwijzing(i) for i in (oud, lid_id) if i)],
                {"gebruikersnaam": naam, "lid": [_lidverwijzing(oud), _lidverwijzing(lid_id)]})
    with _lid_bestaat():
        db.session.commit()
    return naam


def blokkeren(beheerder_id, actor):
    """Het account wordt inactief en alle sessies eindigen (ADR-001)."""
    b = _ander_account(beheerder_id, actor, "blokkeren")
    if b.actief:
        b.actief = False
        b.sessieversie += 1
        log.schrijf(actor, "beheerder.geblokkeerd", [f"beheerder:{b.id}"],
                    {"gebruikersnaam": b.gebruikersnaam})
    db.session.commit()


def deblokkeren(beheerder_id, actor):
    b = _ander_account(beheerder_id, actor, "deblokkeren")
    if not b.actief:
        b.actief = True
        log.schrijf(actor, "beheerder.gedeblokkeerd", [f"beheerder:{b.id}"],
                    {"gebruikersnaam": b.gebruikersnaam})
    db.session.commit()


def verwijderen(beheerder_id, actor):
    """Passkeys, uitnodigingen en persoonlijke tokens gaan mee (ON DELETE CASCADE, met de rechten
    van de eigenaar van de tabel); het log blijft en noemt het aantal tokens (ADR-005)."""
    b = _ander_account(beheerder_id, actor, "verwijderen")
    aantal = db.session.scalar(select(func.count(Token.id)).where(Token.beheerder_id == b.id))
    log.schrijf(actor, "beheerder.verwijderd", [f"beheerder:{b.id}"],
                {"gebruikersnaam": b.gebruikersnaam, "tokens": aantal})
    db.session.delete(b)
    db.session.commit()


def herstellen(beheerder_id, actor):
    """Trekt alle methodes, open uitnodigingen en sessies van een collega in en geeft een nieuwe
    eenmalige code. De helper ziet geen wachtwoord of geheim (ADR-001)."""
    b = _ander_account(beheerder_id, actor, "herstellen")
    if not b.actief:
        db.session.rollback()
        raise Regelfout("Dit account is geblokkeerd. Deblokkeer het eerst.")
    for passkey in b.passkeys:
        db.session.delete(passkey)
    for u in db.session.scalars(select(Uitnodiging).where(Uitnodiging.beheerder_id == b.id)):
        db.session.delete(u)
    _wachtwoord_weg(b)
    b.sessieversie += 1
    code, verloopt_op = _nieuwe_uitnodiging(b)
    log.schrijf(actor, "beheerder.hersteld", [f"beheerder:{b.id}"],
                {"gebruikersnaam": b.gebruikersnaam,
                 "geldig_tot": verloopt_op.isoformat(timespec="minutes")})
    db.session.commit()
    return code


def _wachtwoord_weg(b):
    b.wachtwoordhash = b.totp_geheim = b.laatste_totp_stap = b.geblokkeerd_tot = None
    b.mislukte_pogingen = 0


# Eigen inlogmethodes (BLB-038). De webroute eist een inlog van hooguit 10 minuten geleden.


def _eigen_account(actor):
    # populate_existing: laad_beheerder heeft het account al geladen, zonder vergrendeling
    b = db.session.get(Beheerder, actor.id, with_for_update=True, populate_existing=True)
    if b is None or not b.actief:
        db.session.rollback()
        raise Regelfout("Je account is niet meer actief.")
    return b


def passkey_toevoegen(credential, challenge, actor):
    """Een extra passkey; lopende sessies blijven (ADR-001)."""
    b = _eigen_account(actor)
    naam = f"Passkey {len(b.passkeys) + 1}"
    _passkey_toevoegen(b, credential, challenge, naam)
    log.schrijf(actor, "beheerder.methode_toegevoegd", [f"beheerder:{b.id}"],
                {"methode": "passkey", "naam": naam})
    db.session.commit()


def wachtwoord_toevoegen(wachtwoord, totp_geheim, totp_code, actor):
    """Wachtwoord met TOTP naast een passkey; werkt pas na één juiste code."""
    b = _eigen_account(actor)
    try:
        if b.wachtwoordhash:
            raise Regelfout("Je hebt al een wachtwoord met TOTP.")
        controleer_wachtwoord(b, wachtwoord)
        stap = totp_stap(totp_geheim, totp_code, None)
        if stap is None:
            raise Regelfout("De code uit de authenticator-app klopt niet. Probeer het opnieuw.")
    except Regelfout:
        db.session.rollback()
        raise
    b.wachtwoordhash = _hasher.hash(wachtwoord)
    b.totp_geheim = _fernet().encrypt(totp_geheim.encode())
    b.laatste_totp_stap = stap
    log.schrijf(actor, "beheerder.methode_toegevoegd", [f"beheerder:{b.id}"],
                {"methode": "wachtwoord en TOTP"})
    db.session.commit()


def methode_intrekken(passkey_id, actor):
    """passkey_id None trekt wachtwoord en TOTP in. Minstens één methode blijft. Alle sessies
    van de beheerder eindigen, ook de huidige (ADR-001). Het account wordt eerst vergrendeld,
    zodat twee gelijktijdige intrekkingen niet allebei slagen."""
    b = _eigen_account(actor)
    try:
        if len(b.passkeys) + bool(b.wachtwoordhash) < 2:
            raise Regelfout("Dit is je enige inlogmethode. Voeg eerst een andere toe.")
        if passkey_id is None:
            if not b.wachtwoordhash:
                raise Regelfout("Je hebt geen wachtwoord met TOTP.")
            gegevens = {"methode": "wachtwoord en TOTP"}
            _wachtwoord_weg(b)
        else:
            passkey = next((p for p in b.passkeys if p.id == passkey_id), None)
            if passkey is None:
                raise Regelfout("Deze passkey bestaat niet.")
            gegevens = {"methode": "passkey", "naam": passkey.naam}
            db.session.delete(passkey)
    except Regelfout:
        db.session.rollback()
        raise
    b.sessieversie += 1
    log.schrijf(actor, "beheerder.methode_ingetrokken", [f"beheerder:{b.id}"], gegevens)
    db.session.commit()
