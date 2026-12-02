"""Leesscript vóór de eerste uitrol (#103, #512, #519): zoekt Cc, Cf, Zl en Zp in opgeslagen namen.
Draai in de container web: docker compose exec -T web python - < werk/103-tekens.py"""
import unicodedata
from app import create_app
from app.models import db, Rek, Boot, Bootsoort, Lid, Instelling
app = create_app()
with app.app_context():
    for model, velden in ((Rek, ("naam", "omschrijving")), (Boot, ("naam",)), (Bootsoort, ("naam",)),
                          (Lid, ("naam",)), (Instelling, ("waarde",))):
        for obj in db.session.scalars(db.select(model)):
            for v in velden:
                t = getattr(obj, v) or ""
                cats = {unicodedata.category(c) for c in t} & {"Cc", "Cf", "Zl", "Zp"}
                if cats:
                    print(model.__tablename__, getattr(obj, "id", getattr(obj, "sleutel", "?")), v, sorted(cats))
    print("klaar")
