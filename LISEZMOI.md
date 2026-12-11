# Mon portfolio — kit de départ

Le sujet complet est dans `Projet_Portfolio.pdf`. Démarrage rapide, dans un
terminal ouvert **dans ce dossier** (Python 3.10 ou plus récent) :

```
python -m venv .venv
.venv\Scripts\activate              (macOS, Linux : source .venv/bin/activate)
pip install -r requirements.txt
flask --app app init-db
python remplir.py
flask --app app creer-admin
flask --app app run --debug         puis ouvrir http://127.0.0.1:5000
```

Dans un second terminal :

```
python -m pytest
```

Objectif : **88 passed**. Les fonctions à écrire contiennent
`raise AFaire(...)` ; cherchez « À FAIRE » dans `outils.py`, `schema.sql`,
`db.py`, `pages.py`, `admin.py` et `api.py`.

Ne modifiez pas `tests/`, `a_faire.py` ni `app.py`. Le dossier `instance/`
(base de données, clé secrète) ne doit jamais être publié : il est exclu
par `.gitignore`.

## Repères pour l’oral

- **Étape 0.** Quand je demande une page, Flask choisit une route. La route lit les données via `db.py`, puis renvoie du HTML ou du JSON.
- **Étape 1.** Dans `outils.py`, je peux vérifier un résultat en appelant juste la fonction avec une valeur, sans ouvrir de page.
- **Étape 2.** Dans `schema.sql`, je définis les tables. Dans `db.py`, je mets les valeurs dans les paramètres `?` et je récupère des dictionnaires.
- **Étape 3.** Dans `pages.py`, le filtre des projets et la page du blog viennent de l’URL. Le gabarit met en forme les données.
- **Étape 4.** Si le formulaire est invalide, je garde les champs saisis. Si le message est enregistré, je redirige pour éviter de le renvoyer en rechargeant.
- **Étape 5.** L’admin vérifie le mot de passe avec son hachage. Les routes protégées regardent ensuite la session. Une suppression se fait en POST.
- **Étape 6.** Les routes de l’API utilisent les mêmes fonctions de lecture. Elles renvoient des données JSON et un statut HTTP adapté.
- **Étape 7.** L’hébergeur charge l’objet `application` dans `wsgi.py`. La base et la clé restent dans le dossier `instance/` de l’hébergement.
- **Section 10.** Dans l’admin, je peux créer, modifier et supprimer un projet. Dans le blog, la recherche porte sur le titre et le contenu des articles publiés. Les tests sont dans `tests/test_extensions.py`.

## Données pour le premier déploiement

Pour remplir une base neuve avec les données de Nathan, utiliser `python remplir.py --profil nathan`
à la place de `python remplir.py`. Le profil d’exemple reste disponible. Sur une base en service,
ne pas relancer `init-db` ou `remplir.py` pour faire une mise à jour du code. Ils réinitialisent des données.
Les deux extensions utilisent les tables existantes.
