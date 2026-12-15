"""Héberge les deux applications Flask derrière une même adresse."""
import os
from pathlib import Path

from werkzeug.middleware.dispatcher import DispatcherMiddleware

from app import create_app
from config import DOSSIER_INSTANCE


def creer_binome(dossier=DOSSIER_INSTANCE, *, https=True):
    dossier = Path(dossier)
    applications = {}
    for profil, prefixe in (("nathan", "/"), ("raphael", "/raphael")):
        # Je garde une base et une clé distinctes pour chaque portfolio.
        # PORTFOLIO_BDD_NATHAN permet de réutiliser sa base de production.
        base = Path(os.environ.get(f"PORTFOLIO_BDD_{profil.upper()}", dossier / f"{profil}.db"))
        cle = (dossier / f"{profil}.key").read_text(encoding="utf-8").strip()
        applications[profil] = create_app({
            "PORTFOLIO_PROFIL": profil,
            "BASE_DE_DONNEES": str(base),
            "SECRET_KEY": cle,
            "SESSION_COOKIE_NAME": f"portfolio_{profil}",
            "SESSION_COOKIE_PATH": prefixe,
            "SESSION_COOKIE_SECURE": https,
        })

    # Le préfixe est transmis à Flask. url_for l'ajoute aux liens et aux formulaires.
    return DispatcherMiddleware(applications["nathan"], {"/raphael": applications["raphael"]})


# PythonAnywhere importe cette variable après la préparation des bases et des clés.
application = creer_binome(https=os.environ.get("PORTFOLIO_HTTP_LOCAL") != "1")


if __name__ == "__main__":
    from werkzeug.serving import run_simple

    run_simple("127.0.0.1", 5000, application)
