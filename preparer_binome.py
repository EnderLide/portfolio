"""Prépare deux bases de départ. Les bases existantes restent en place."""
import os
import secrets
from pathlib import Path
from tempfile import TemporaryDirectory

import db
import profil_nathan
from app import create_app
from config import DOSSIER_INSTANCE
from remplir import remplir


def preparer():
    DOSSIER_INSTANCE.mkdir(mode=0o700, exist_ok=True)
    for profil in ("nathan", "raphael"):
        base = Path(os.environ.get(f"PORTFOLIO_BDD_{profil.upper()}", DOSSIER_INSTANCE / f"{profil}.db"))
        if not base.exists():
            # Je prépare le fichier entièrement avant de l'installer.
            # Un nouvel appel ne doit pas écraser une base déjà en service.
            with TemporaryDirectory(dir=base.parent) as dossier:
                provisoire = Path(dossier) / "portfolio.db"
                app = create_app({"BASE_DE_DONNEES": str(provisoire), "PORTFOLIO_PROFIL": profil})
                with app.app_context():
                    db.init_db()
                if profil == "nathan":
                    n = profil_nathan
                    remplir(provisoire, n.PROFIL, n.EXPERIENCES, n.COMPETENCES, n.PROJETS, n.ARTICLES)
                else:
                    remplir(provisoire)
                try:
                    os.link(provisoire, base)
                except FileExistsError:
                    pass

        cle = DOSSIER_INSTANCE / f"{profil}.key"
        if not cle.exists():
            with TemporaryDirectory(dir=DOSSIER_INSTANCE) as dossier:
                provisoire = Path(dossier) / "session.key"
                provisoire.write_text(secrets.token_hex(32), encoding="utf-8")
                provisoire.chmod(0o600)
                try:
                    os.link(provisoire, cle)
                except FileExistsError:
                    pass
        print(f"Base {profil} prête.", flush=True)


if __name__ == "__main__":
    preparer()
