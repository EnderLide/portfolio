"""Étape 5 — L'espace d'administration (adresse /admin/...).

Vous seul(e) devez pouvoir écrire un article ou lire vos messages.
Principe :
  1. /admin/connexion vérifie l'identifiant et le mot de passe ;
  2. s'ils sont bons, on écrit session["admin"] = identifiant. Flask range
     la session dans un cookie SIGNÉ avec la clé secrète : le visiteur peut
     le lire mais pas le falsifier ;
  3. chaque route protégée porte le décorateur @login_requis (fourni), qui
     renvoie vers /admin/connexion si session ne contient pas "admin".

Les routes qui MODIFIENT quelque chose n'acceptent que POST : un simple
lien (GET) ne doit jamais pouvoir supprimer un article.
"""
from datetime import date
from functools import wraps
from urllib.parse import urlsplit

from flask import (Blueprint, abort, flash, redirect, render_template,
                   request, session, url_for)
from werkzeug.security import check_password_hash

import db
from outils import liste_technologies

admin = Blueprint("admin", __name__)


# --------------------------------------------------------------------------
# Fourni
# --------------------------------------------------------------------------
def login_requis(vue):
    """Décorateur : la route n'est accessible qu'une fois connecté.

    Un décorateur est une fonction qui reçoit une fonction et en renvoie
    une autre, qui « l'enveloppe ». Écrire @login_requis au-dessus d'une
    route revient à écrire  route = login_requis(route).
    """
    @wraps(vue)
    def vue_protegee(*args, **kwargs):
        if "admin" not in session:
            return redirect(url_for("admin.connexion", suivant=request.script_root + request.path))
        return vue(*args, **kwargs)
    return vue_protegee


@admin.route("/deconnexion", methods=["POST"])
def deconnexion():
    session.clear()
    flash("Vous êtes déconnecté(e).", "info")
    return redirect(url_for("pages.accueil"))


@admin.route("/messages")
@login_requis
def messages():
    return render_template("admin/messages.html", messages=db.lister_messages())


# --------------------------------------------------------------------------
# Connexion et gestion des articles et messages
# --------------------------------------------------------------------------
def verifier_admin(identifiant, mot_de_passe):
    """Vérifie les identifiants avec le hachage enregistré en base."""
    ligne = db.lire_admin()
    if ligne is None:
        return False
    return (ligne["identifiant"] == identifiant
            and check_password_hash(ligne["mot_de_passe_hash"], mot_de_passe))


@admin.route("/connexion", methods=["GET", "POST"])
def connexion():
    """Affiche le formulaire ou ouvre la session après vérification."""
    if request.method == "POST":
        identifiant = request.form.get("identifiant", "")
        mot_de_passe = request.form.get("mot_de_passe", "")
        if verifier_admin(identifiant, mot_de_passe):
            # Flask garde cette info dans un cookie signé après la connexion.
            session["admin"] = identifiant
            flash("Bienvenue !", "succes")
            suivant = request.args.get("suivant", "")
            # Anti « open redirect » : seulement une adresse interne /admin/...
            if suivant.startswith(request.script_root + "/admin/"):
                return redirect(suivant)
            return redirect(url_for("admin.tableau"))
        flash("Identifiant ou mot de passe incorrect.", "erreur")
        return render_template("admin/connexion.html"), 401
    return render_template("admin/connexion.html")


@admin.route("/")
@login_requis
def tableau():
    """Compte les publications, les brouillons et les messages non lus."""
    nb_publies = db.compter_articles()
    nb_brouillons = db.compter_articles(publies_seulement=False) - nb_publies
    nb_non_lus = db.compter_messages_non_lus()
    return render_template("admin/tableau.html",
                           nb_publies=nb_publies,
                           nb_brouillons=nb_brouillons,
                           nb_non_lus=nb_non_lus)


@admin.route("/articles")
@login_requis
def articles():
    """Liste tous les articles, y compris les brouillons."""
    return render_template("admin/articles.html",
                           articles=db.lister_articles(publies_seulement=False))


def lire_formulaire_article(formulaire):
    """Récupère les champs et indique ceux qui sont à corriger."""
    valeurs = {
        "titre": formulaire.get("titre", "").strip(),
        "contenu": formulaire.get("contenu", "").strip(),
        "publie": "publie" in formulaire,   # case non cochée = champ absent
    }
    erreurs = {}
    if not valeurs["titre"]:
        erreurs["titre"] = "Le titre est obligatoire."
    if not valeurs["contenu"]:
        erreurs["contenu"] = "Le contenu est obligatoire."
    return valeurs, erreurs


@admin.route("/articles/nouveau", methods=["GET", "POST"])
@login_requis
def nouvel_article():
    """Affiche le formulaire ou enregistre un nouvel article."""
    if request.method == "POST":
        valeurs, erreurs = lire_formulaire_article(request.form)
        if erreurs:
            return render_template("admin/article_form.html", valeurs=valeurs,
                                   erreurs=erreurs, article=None), 400
        db.creer_article(valeurs["titre"], valeurs["contenu"], valeurs["publie"])
        flash("Article créé.", "succes")
        return redirect(url_for("admin.articles"))
    return render_template("admin/article_form.html", valeurs={}, erreurs={},
                           article=None)


@admin.route("/articles/<int:id_article>/modifier", methods=["GET", "POST"])
@login_requis
def modifier_article(id_article):
    """Recharge les champs existants puis enregistre les corrections."""
    article = db.article_par_id(id_article)
    if article is None:
        abort(404)
    if request.method == "POST":
        valeurs, erreurs = lire_formulaire_article(request.form)
        if erreurs:
            return render_template("admin/article_form.html", valeurs=valeurs,
                                   erreurs=erreurs, article=article), 400
        db.modifier_article(id_article, valeurs["titre"], valeurs["contenu"],
                            valeurs["publie"])
        flash("Article modifié.", "succes")
        return redirect(url_for("admin.articles"))
    valeurs = {"titre": article["titre"], "contenu": article["contenu"],
               "publie": bool(article["publie"])}
    return render_template("admin/article_form.html", valeurs=valeurs,
                           erreurs={}, article=article)


@admin.route("/articles/<int:id_article>/supprimer", methods=["POST"])
@login_requis
def supprimer_article(id_article):
    """Supprime un article existant après un POST."""
    if db.article_par_id(id_article) is None:
        abort(404)
    db.supprimer_article(id_article)
    flash("Article supprimé.", "succes")
    return redirect(url_for("admin.articles"))


@admin.route("/messages/<int:id_message>/lu", methods=["POST"])
@login_requis
def message_lu(id_message):
    """Passe le message en lu et signale un identifiant inconnu."""
    if db.marquer_lu(id_message) == 0:     # rowcount = 0 : id inconnu
        abort(404)
    return redirect(url_for("admin.messages"))


# --------------------------------------------------------------------------
# Section 10 : gestion des projets depuis l'administration
# --------------------------------------------------------------------------
@admin.route("/projets")
@login_requis
def projets():
    return render_template("admin/projets.html", projets=db.lister_projets())


def lire_formulaire_projet(formulaire):
    champs = ("titre", "resume", "description", "technologies", "lien_code", "lien_demo", "date")
    valeurs = {champ: formulaire.get(champ, "").strip() for champ in champs}
    erreurs = {}
    for champ in ("titre", "resume", "description"):
        if not valeurs[champ]:
            erreurs[champ] = "Ce champ est obligatoire."

    # La date est stockée en AAAA-MM pour garder le tri par date.
    mois = valeurs["date"]
    try:
        if date.fromisoformat(mois + "-01").isoformat()[:7] != mois:
            raise ValueError
    except ValueError:
        erreurs["date"] = "Indiquez un mois au format AAAA-MM."

    for champ in ("lien_code", "lien_demo"):
        lien = valeurs[champ]
        if lien:
            try:
                url = urlsplit(lien)
                if url.scheme not in ("http", "https") or not url.hostname:
                    erreurs[champ] = "Indiquez une URL complète (http ou https)."
            except ValueError:
                erreurs[champ] = "Indiquez une URL complète (http ou https)."
    return valeurs, erreurs


@admin.route("/projets/nouveau", methods=["GET", "POST"])
@admin.route("/projets/<int:id_projet>/modifier", methods=["GET", "POST"])
@login_requis
def formulaire_projet(id_projet=None):
    projet = None
    if id_projet is not None:
        projet = db.projet_par_id(id_projet)
        if projet is None:
            abort(404)

    # Création et édition utilisent les mêmes champs et la même validation.
    if request.method == "GET":
        return render_template("admin/projet_form.html", valeurs=projet or {},
                               erreurs={}, projet=projet)

    valeurs, erreurs = lire_formulaire_projet(request.form)
    if erreurs:
        return render_template("admin/projet_form.html", valeurs=valeurs,
                               erreurs=erreurs, projet=projet), 400

    valeurs["technologies"] = ", ".join(liste_technologies(valeurs["technologies"]))
    for champ in ("lien_code", "lien_demo"):
        valeurs[champ] = valeurs[champ] or None

    if projet is None:
        db.creer_projet(**valeurs)
        flash("Projet créé.", "succes")
    else:
        if not db.modifier_projet(id_projet, **valeurs):
            abort(404)
        flash("Projet modifié.", "succes")
    return redirect(url_for("admin.projets"))


@admin.route("/projets/<int:id_projet>/supprimer", methods=["POST"])
@login_requis
def supprimer_projet(id_projet):
    if not db.supprimer_projet(id_projet):
        abort(404)
    flash("Projet supprimé.", "succes")
    return redirect(url_for("admin.projets"))
