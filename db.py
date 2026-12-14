"""Étape 2 — Accès à la base de données SQLite.

Tout le SQL du site est dans ce fichier, et nulle part ailleurs : les
routes (pages.py, admin.py, api.py) appellent ces fonctions, sans jamais
écrire de requête elles-mêmes.

RÈGLE DE SÉCURITÉ, sans exception : une valeur venue de l'extérieur
(formulaire, URL) n'est JAMAIS collée dans le texte SQL avec + ou un
f-string. On écrit un « ? » et on passe la valeur à part :

    requete("SELECT * FROM projets WHERE slug = ?", (slug,), une=True)

sinon, n'importe quel visiteur peut faire exécuter son propre SQL
(« injection SQL »).

Chaque fonction RENVOIE des dict (ou une liste de dict), jamais des objets
sqlite3 : les pages et l'API JSON les utilisent directement.
"""
import sqlite3
from datetime import datetime

import click
from flask import current_app, g
from werkzeug.security import generate_password_hash

from outils import liste_technologies, slugifier

# --------------------------------------------------------------------------
# Fourni : connexion, création des tables, commandes flask
# --------------------------------------------------------------------------
def connexion():
    """La connexion à la base, ouverte une fois par requête HTTP (dans g)."""
    if "bdd" not in g:
        g.bdd = sqlite3.connect(current_app.config["BASE_DE_DONNEES"])
        g.bdd.row_factory = sqlite3.Row      # lignes lisibles par nom de colonne
        g.bdd.execute("PRAGMA foreign_keys = ON")
    return g.bdd


def fermer_connexion(exception=None):
    bdd = g.pop("bdd", None)
    if bdd is not None:
        bdd.close()


def requete(sql, parametres=(), une=False):
    """Exécute un SELECT et renvoie une liste de dict (ou UN dict / None
    si une=True)."""
    curseur = connexion().execute(sql, parametres)
    lignes = curseur.fetchall()
    curseur.close()
    if une:
        return dict(lignes[0]) if lignes else None
    return [dict(ligne) for ligne in lignes]


def executer(sql, parametres=()):
    """Exécute un INSERT / UPDATE / DELETE, l'enregistre (commit), et
    renvoie le curseur : curseur.lastrowid est l'id de la ligne insérée,
    curseur.rowcount le nombre de lignes modifiées."""
    bdd = connexion()
    curseur = bdd.execute(sql, parametres)
    bdd.commit()
    return curseur


def maintenant():
    """Date et heure actuelles, au format « AAAA-MM-JJ HH:MM »."""
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def init_db():
    with current_app.open_resource("schema.sql") as fichier:
        connexion().executescript(fichier.read().decode("utf-8"))


def creer_admin(identifiant, mot_de_passe):
    executer("DELETE FROM admin")
    executer("INSERT INTO admin (id, identifiant, mot_de_passe_hash) VALUES (1, ?, ?)",
             (identifiant, generate_password_hash(mot_de_passe)))


@click.command("init-db")
def commande_init_db():
    """Efface et recrée toutes les tables."""
    init_db()
    click.echo("Base de données initialisée.")


@click.command("creer-admin")
@click.option("--identifiant", prompt=True)
@click.password_option("--mot-de-passe", prompt="Mot de passe")
def commande_creer_admin(identifiant, mot_de_passe):
    """Crée (ou remplace) le compte administrateur."""
    creer_admin(identifiant, mot_de_passe)
    click.echo(f"Administrateur « {identifiant} » enregistré.")


def init_app(app):
    app.teardown_appcontext(fermer_connexion)
    app.cli.add_command(commande_init_db)
    app.cli.add_command(commande_creer_admin)


# --------------------------------------------------------------------------
# Profil, CV — la première fonction est écrite (modèle)
# --------------------------------------------------------------------------
def lire_admin():
    return requete("SELECT identifiant, mot_de_passe_hash FROM admin WHERE id = 1", une=True)


def lire_profil():
    """Le profil (un dict), ou None si la table est vide."""
    return requete("SELECT * FROM profil WHERE id = 1", une=True)


def lister_experiences(categorie):
    return requete(
        "SELECT * FROM experiences WHERE categorie = ? ORDER BY debut DESC, id DESC",
        (categorie,),
    )


def competences_par_categorie():
    # Je regroupe les lignes par catégorie pour les afficher en blocs dans le CV.
    groupes = {}
    lignes = requete(
        "SELECT nom, niveau, categorie FROM competences "
        "ORDER BY categorie, niveau DESC, nom"
    )
    for c in lignes:
        categorie = c.pop("categorie")
        groupes.setdefault(categorie, []).append(c)
    return groupes


# --------------------------------------------------------------------------
# Projets
# --------------------------------------------------------------------------
def _decouper_technologies(texte):
    return liste_technologies(texte or "")


def _preparer_projet(projet):
    projet["technologies"] = _decouper_technologies(projet["technologies"])
    return projet



def lister_projets(limite=None, techno=None):
    projets = [_preparer_projet(p) for p in
               requete("SELECT * FROM projets ORDER BY date DESC, id DESC")]
    # Je filtre sur le nom entier de la techno, même si la casse change.
    if techno:
        voulu = techno.strip().lower()
        projets = [
            p for p in projets
            if voulu in [t.lower() for t in p["technologies"]]
        ]
    # Je filtre avant de couper la liste, sinon je risque de rater un projet plus ancien.
    if limite is not None:
        projets = projets[:limite]
    return projets


def projet_par_slug(slug):
    projet = requete("SELECT * FROM projets WHERE slug = ?", (slug,), une=True)
    return _preparer_projet(projet) if projet else None


def toutes_technologies():
    vues = {}
    for p in requete("SELECT technologies FROM projets"):
        for t in _decouper_technologies(p["technologies"]):
            vues.setdefault(t.lower(), t)
    return sorted(vues.values(), key=str.lower)


def projet_par_id(id_projet):
    # Le formulaire d'édition utilise la chaîne de technos telle qu'elle est stockée.
    return requete("SELECT * FROM projets WHERE id = ?", (id_projet,), une=True)


def creer_projet(titre, resume, description, technologies, lien_code, lien_demo, date):
    base = slugifier(titre) or "projet"
    slug = base
    numero = 2
    bdd = connexion()
    with bdd:
        # Je réserve l'écriture le temps de choisir et d'enregistrer un slug libre.
        bdd.execute("BEGIN IMMEDIATE")
        while requete("SELECT id FROM projets WHERE slug = ?", (slug,), une=True):
            slug = f"{base}-{numero}"
            numero += 1
        curseur = bdd.execute(
            "INSERT INTO projets (titre, slug, resume, description, technologies, "
            "lien_code, lien_demo, date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (titre, slug, resume, description, technologies, lien_code, lien_demo, date),
        )
        return curseur.lastrowid


def modifier_projet(id_projet, titre, resume, description, technologies, lien_code, lien_demo, date):
    # Je garde le slug pour que l'ancienne adresse du projet fonctionne toujours.
    return executer(
        "UPDATE projets SET titre = ?, resume = ?, description = ?, technologies = ?, "
        "lien_code = ?, lien_demo = ?, date = ? WHERE id = ?",
        (titre, resume, description, technologies, lien_code, lien_demo, date, id_projet),
    ).rowcount


def supprimer_projet(id_projet):
    return executer("DELETE FROM projets WHERE id = ?", (id_projet,)).rowcount


# --------------------------------------------------------------------------
# Articles du blog
# --------------------------------------------------------------------------
def _filtre_articles(publies_seulement, recherche):
    # Même filtre pour compter les résultats et afficher la page.
    conditions = ["publie = 1"] if publies_seulement else []
    parametres = ()
    if recherche:
        # Les % que j'ajoute servent à chercher au milieu du texte.
        # Les % et _ saisis par le visiteur restent des caractères ordinaires.
        terme = recherche.replace("!", "!!").replace("%", "!%").replace("_", "!_")
        motif = f"%{terme}%"
        conditions.append("(titre LIKE ? ESCAPE '!' OR contenu LIKE ? ESCAPE '!')")
        parametres = (motif, motif)
    return (" WHERE " + " AND ".join(conditions) if conditions else ""), parametres


def compter_articles(publies_seulement=True, recherche=None):
    filtre, parametres = _filtre_articles(publies_seulement, recherche)
    return requete("SELECT COUNT(*) AS n FROM articles" + filtre, parametres, une=True)["n"]


def lister_articles(limite=None, decalage=0, publies_seulement=True, recherche=None):
    filtre, parametres = _filtre_articles(publies_seulement, recherche)
    sql = "SELECT * FROM articles" + filtre + " ORDER BY cree_le DESC, id DESC"
    if limite is not None:
        sql += " LIMIT ? OFFSET ?"
        parametres += (limite, decalage)
    return requete(sql, parametres)


def article_par_slug(slug, publies_seulement=True):
    sql = "SELECT * FROM articles WHERE slug = ?"
    if publies_seulement:
        sql += " AND publie = 1"
    return requete(sql, (slug,), une=True)


def article_par_id(id_article):
    return requete("SELECT * FROM articles WHERE id = ?", (id_article,), une=True)


def slug_disponible(titre, id_article=None):
    # Un même titre peut être utilisé plusieurs fois : j'ajoute alors un numéro.
    base = slugifier(titre) or "article"
    slug = base
    n = 2
    while True:
        existant = requete("SELECT id FROM articles WHERE slug = ?", (slug,), une=True)
        if existant is None or existant["id"] == id_article:
            return slug
        slug = f"{base}-{n}"
        n += 1


def creer_article(titre, contenu, publie):
    slug = slug_disponible(titre)
    curseur = executer(
        "INSERT INTO articles (titre, slug, contenu, publie) VALUES (?, ?, ?, ?)",
        (titre, slug, contenu, 1 if publie else 0),
    )
    return curseur.lastrowid


def modifier_article(id_article, titre, contenu, publie):
    curseur = executer(
        "UPDATE articles SET titre = ?, contenu = ?, publie = ?, "
        "modifie_le = strftime('%Y-%m-%d %H:%M', 'now', 'localtime') WHERE id = ?",
        (titre, contenu, 1 if publie else 0, id_article),
    )
    return curseur.rowcount


def supprimer_article(id_article):
    curseur = executer("DELETE FROM articles WHERE id = ?", (id_article,))
    return curseur.rowcount


# --------------------------------------------------------------------------
# Messages reçus par le formulaire de contact
# --------------------------------------------------------------------------
def ajouter_message(nom, email, sujet, contenu):
    curseur = executer(
        "INSERT INTO messages (nom, email, sujet, contenu) VALUES (?, ?, ?, ?)",
        (nom, email, sujet, contenu),
    )
    return curseur.lastrowid



def lister_messages():
    return requete("SELECT * FROM messages ORDER BY lu ASC, recu_le DESC, id DESC")


def marquer_lu(id_message):
    curseur = executer("UPDATE messages SET lu = 1 WHERE id = ?", (id_message,))
    return curseur.rowcount



def compter_messages_non_lus():
    return requete("SELECT COUNT(*) AS n FROM messages WHERE lu = 0", une=True)["n"]


def remplacer_contenu(chemin_bdd, profil, experiences, competences, projets, articles):
    """Recharge le contenu public en une transaction. Les messages et le compte restent en place."""
    bdd = sqlite3.connect(chemin_bdd)
    try:
        # Si une insertion échoue, SQLite annule aussi les suppressions précédentes.
        with bdd:
            # La liste des tables est fixée ici, elle ne dépend jamais du visiteur.
            for table in ("profil", "experiences", "competences", "projets"):
                bdd.execute(f"DELETE FROM {table}")
            bdd.execute(
                "INSERT INTO profil (id, nom, titre, bio, email, ville, github, linkedin) "
                "VALUES (1, :nom, :titre, :bio, :email, :ville, :github, :linkedin)", profil)
            bdd.executemany(
                "INSERT INTO experiences (categorie, titre, organisation, lieu, debut, fin, description) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)", experiences)
            bdd.executemany("INSERT INTO competences (nom, categorie, niveau) VALUES (?, ?, ?)",
                            competences)
            bdd.executemany(
                "INSERT INTO projets (titre, slug, resume, description, technologies, lien_code, "
                "lien_demo, date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", projets)
            bdd.execute("DELETE FROM articles")
            bdd.executemany(
                "INSERT INTO articles (titre, slug, contenu, publie, cree_le) VALUES (?, ?, ?, ?, ?)",
                    articles)
    finally:
        bdd.close()
