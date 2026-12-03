"""Toegangslog van Gunicorn in het formaat zonder_code (ADR-013, #5, #14).

Eén regel per verzoek: adres, tijd, methode, pad, status en bytes. Het pad staat er zonder
querystring (geen zoektermen) en de code van een uitnodiging is gemaskeerd. Een pad met
procentcodering staat er tot het eerste %, zodat ook /%2Fuitnodiging/<code> geen code toont (#72). De healthcheck van
Docker zelf (zonder proxy) komt er niet in. Het adres is dat van ProxyFix, dus van de client.
De foutlog van Gunicorn (gunicorn.error) krijgt hetzelfde masker, zonder querystring, op elk pad in
het bericht (#528).
"""

import logging
import re

from gunicorn import glogging


def _zonder_code(pad):
    if pad.startswith("/uitnodiging/"):
        return "/uitnodiging/..."
    if "%" in pad:
        return pad[:pad.index("%")] + "..."
    return pad


class _Masker(logging.Filter):
    # Gunicorn logt bij een fout buiten Flask 'Error handling request <uri>' (#528).
    def filter(self, record):
        record.msg = re.sub(r"/\S*", lambda m: _zonder_code(m.group().split("?", 1)[0]), record.getMessage())
        record.args = None
        return True


_MASKER = _Masker()  # één object: addFilter voegt het bij een herstart van setup niet dubbel toe


class Toegangslog(glogging.Logger):
    def setup(self, cfg):
        super().setup(cfg)
        self.error_log.addFilter(_MASKER)

    def access(self, resp, req, environ, request_time):
        if not self.access_log_enabled:
            return
        # Ruw pad, niet PATH_INFO: gedecodeerde tekens als %0a kunnen geen eigen regel maken.
        pad = environ.get("RAW_URI", "").split("?", 1)[0]
        if pad.startswith("/health/") and "HTTP_X_FORWARDED_FOR" not in environ:
            return
        pad = _zonder_code(pad)
        status = str(resp.status).split(None, 1)[0]
        self.access_log.info('%s %s "%s %s" %s %s', environ.get("REMOTE_ADDR", "-"), self.now(),
                             environ.get("REQUEST_METHOD", "-"), pad, status, resp.sent or 0)
