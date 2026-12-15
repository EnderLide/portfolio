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

## Héberger les deux portfolios sur PythonAnywhere

Nathan utilise la racine du domaine. Raphaël utilise le chemin `/raphael/`.
Les deux ont leur formulaire, leur API, leur administration et leur base SQLite.

1. Installer les dépendances dans le virtualenv de l'application.
2. Exécuter `python preparer_binome.py` depuis le dossier du projet. Les bases
   existantes sont conservées. Pour réutiliser une base de production, définir
   la variable correspondante `PORTFOLIO_BDD_NATHAN` ou `PORTFOLIO_BDD_RAPHAEL`
   au même chemin absolu dans la console et dans la configuration WSGI.
3. Dans le fichier WSGI de l'application, ajouter le chemin absolu du projet à
   `sys.path`, puis importer `application` depuis `wsgi_binome`.
4. Activer HTTPS et recharger l'application. Flask sert les fichiers statiques
   sous `/static/` et `/raphael/static/`. Si une règle de fichiers statiques
   existe déjà dans le panneau Web, vérifier qu'elle pointe vers cette version.
5. Pour créer le compte admin d'un profil, passer sa base via `PORTFOLIO_BDD`
   à la commande `python -m flask --app app creer-admin`. Cette commande remplace
   le compte admin de la base sélectionnée.

En local, sous macOS ou Linux :
```bash
python preparer_binome.py
PORTFOLIO_HTTP_LOCAL=1 python wsgi_binome.py
```

Sous PowerShell, définir `$env:PORTFOLIO_HTTP_LOCAL = "1"` avant de lancer Flask.
Ouvrir ensuite `http://127.0.0.1:5000/` et `http://127.0.0.1:5000/raphael/`.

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

## Lire le code dans l'ordre

Le navigateur demande une URL. En ligne, `wsgi_binome.py` choisit le profil.
`app.py` construit l'application et enregistre ses routes. Si je clique sur
une carte, `pages.py` reçoit le slug, `db.py` cherche la fiche dans SQLite et
Jinja affiche `templates/projet.html`. La route correspondante dans `api.py`
réutilise la même lecture et renvoie du JSON. `outils.py` regroupe les calculs
et validations qui peuvent être testés sans démarrer le site.

Pour comprendre un message envoyé, suivre `pages.contact`,
`outils.valider_contact` puis `db.ajouter_message`. Dans `admin.py`, le
décorateur `login_requis` vérifie la session avant d'afficher les messages.
`static/style_nathan.css` règle la présentation. Le calcul de vitesse
de l'accueil se trouve dans `static/gaine.js`.

Le dépôt du binôme est privé. Le code à consulter est sur la
[branche du rendu](https://github.com/EnderLide/portfolio/tree/rendu-binome-2026).

Dans `.gitignore`, j'indique des chemins et des motifs, comme `instance/`.
Les valeurs des clés restent sur le serveur et sont générées à l'installation.
Une règle d'exclusion s'applique aux fichiers non suivis. Elle ne retire pas un
fichier déjà enregistré dans Git.
