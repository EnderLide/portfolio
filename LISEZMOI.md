# Portfolio Flask — Nathan Méric et Raphaël Lallement

Ce dossier contient le serveur commun, les gabarits et ces deux profils.
L'historique GitHub est recensé dans `HISTORIQUE_GITHUB.md`.

## Lancer sur une base neuve

Depuis le dossier portfolio, avec Python 3.10 ou plus récent, sous Windows PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:PORTFOLIO_PROFIL="nathan"
$env:PORTFOLIO_BDD="instance/nathan.db"
python -m flask --app app init-db
python remplir.py
python -m flask --app app creer-admin
python -m flask --app app run --port 5000
```

Sous macOS ou Linux, utiliser `source .venv/bin/activate`, puis
`export PORTFOLIO_PROFIL=nathan` et `export PORTFOLIO_BDD=instance/nathan.db`.
Créer le dossier `instance` si une clé SECRET_KEY est déjà définie et que le dossier manque.
Dans un deuxième terminal, utiliser le profil `raphael`, la base `instance/raphael.db`
et le port 5001. Garder les variables du profil pour chaque redémarrage.

**Aux démarrages suivants**, relancer uniquement le serveur avec les variables du profil.
`init-db` efface les tables. `remplir.py` remplace les projets, articles et données du profil.
Ne jamais envoyer le dossier instance, la base ou les clés sur GitHub.

## Deux publications Netlify

`python export_netlify.py` construit deux ZIP dans `exports/` à partir des profils de départ.
On peut les déposer séparément sur Netlify. Les bases temporaires isolent les données
publiques des messages et des identifiants. Les changements effectués en administration
sur une autre base ne sont donc pas repris automatiquement.
Le filtre et la recherche s’exécutent dans le navigateur. Le contact de Nathan renvoie vers
PythonAnywhere. Pour tester les routes POST, l’API et l’administration des deux profils,
lancer Flask en local. Sur un hébergement Python, le point d’entrée est `wsgi.application`.

## Dans quel ordre lire le code ?

- **Étape 0.** `app.py` crée Flask et rattache les routes publiques, admin et API.
- **Étape 1.** `outils.py` nettoie et valide les entrées, crée les slugs et calcule la pagination.
- **Étape 2.** `schema.sql` crée les tables. `db.py` lit et écrit avec des paramètres.
- **Étape 3.** `pages.py` transforme les demandes en pages HTML avec Jinja.
- **Étape 4.** Le contact valide les champs, enregistre le message et redirige.
- **Étape 5.** `admin.py` vérifie le hachage et la session avant les actions protégées.
- **Étape 6.** `api.py` renvoie les données publiques en JSON.
- **Étape 7.** `wsgi.py` donne à l'hébergeur le point d'entrée de Flask.
- **Extensions.** Le blog recherche dans les articles publics. L'admin peut créer,
  modifier et supprimer des projets. Les tests sont dans `tests/test_extensions.py`.

Exécuter `python -m pytest` pour lancer les 88 tests du sujet et les 7 tests d'extension.
