"""Étapes 3 et 4 — Les pages publiques du portfolio.

Une route = une URL + une fonction qui RENVOIE la réponse. Ici, presque
toujours : render_template("gabarit.html", variable=valeur, ...).
Je choisis le gabarit selon le profil. Le CV, les projets et le blog gardent
les mêmes routes pour les deux membres du binôme.
"""
from flask import (Blueprint, abort, current_app, flash, redirect,
                   render_template, request, url_for)

import db
from outils import paginer, temps_de_lecture, valider_contact

pages = Blueprint("pages", __name__)


@pages.route("/")
def accueil():
    # Je limite la sélection ici. La page Projets garde la liste complète.
    # Le profil actif choisit la mise en page, et PORTFOLIO_BDD choisit la base.
    page = "accueil_nathan.html" if current_app.config["PORTFOLIO_PROFIL"] == "nathan" else "accueil.html"
    return render_template(
        page,
        projets=db.lister_projets(limite=3),
        articles=db.lister_articles(limite=3),
    )


@pages.route("/cv")
def cv():
    """Gabarit cv.html ; variables : experiences (catégorie "pro"),
    formations (catégorie "formation"), competences (le dict de
    competences_par_categorie)."""
    return render_template(
        "cv.html",
        experiences=db.lister_experiences("pro"),
        formations=db.lister_experiences("formation"),
        competences=db.competences_par_categorie(),
    )


@pages.route("/projets")
def projets():
    """Gabarit projets.html ; variables : projets, technologies (toutes,
    pour les boutons de filtre), techno (le filtre choisi, ou None).
    Le filtre arrive dans l'URL :  /projets?techno=Flask"""
    # Le filtre est dans l'URL, donc le visiteur peut partager la page filtrée.
    techno = request.args.get("techno")
    return render_template(
        "projets.html",
        projets=db.lister_projets(techno=techno),
        technologies=db.toutes_technologies(),
        techno=techno,
    )


@pages.route("/projets/<slug>")
def projet(slug):
    """Gabarit projet.html ; variable : projet. Projet inconnu → 404."""
    le_projet = db.projet_par_slug(slug)
    if le_projet is None:
        abort(404)
    return render_template("projet.html", projet=le_projet)


@pages.route("/blog")
def blog():
    """Gabarit blog.html ; variables : articles (ceux de la page), pagination
    (le dict de paginer). Seuls les articles PUBLIÉS apparaissent ; le nombre
    par page est current_app.config["ARTICLES_PAR_PAGE"]. La page arrive dans
    l'URL :  /blog?page=2  (page 1 si absente ou pas un nombre)."""
    page = request.args.get("page", 1, type=int)
    par_page = current_app.config["ARTICLES_PAR_PAGE"]

    recherche = request.args.get("q", "").strip()
    # Je compte d'abord les résultats pour borner le numéro de page.
    nb_articles = db.compter_articles(recherche=recherche)
    pagination = paginer(nb_articles, page, par_page)
    articles = db.lister_articles(
        limite=par_page, decalage=pagination["decalage"], recherche=recherche,
    )
    return render_template(
        "blog.html", articles=articles, pagination=pagination, recherche=recherche,
    )


@pages.route("/blog/<slug>")
def article(slug):
    """Gabarit article.html ; variables : article, minutes (temps de lecture).
    Article inconnu OU brouillon → 404."""
    # Côté public, un brouillon se comporte comme un article introuvable.
    l_article = db.article_par_slug(slug)
    if l_article is None:
        abort(404)
    minutes = temps_de_lecture(l_article["contenu"])
    return render_template("article.html", article=l_article, minutes=minutes)



@pages.route("/contact", methods=["GET", "POST"])
def contact():
    """Gabarit contact.html ; variables : erreurs (dict) et valeurs (ce que
    le visiteur a déjà tapé, pour ne pas lui faire tout retaper).
    Le GET affiche le formulaire, le POST vérifie les champs et enregistre le message.
    """
    if request.method == "POST":
        # Anti-robot : le champ caché « site_web » est rempli -> on fait
        # comme si tout allait bien, mais on n'enregistre rien.
        if request.form.get("site_web"):
            flash("Merci, votre message a bien été envoyé.", "succes")
            return redirect(url_for("pages.contact"))

        valeurs = request.form.to_dict()
        erreurs = valider_contact(request.form)

        if erreurs:
            # Formulaire réaffiché avec les valeurs déjà tapées, code 400
            return render_template("contact.html",
                                   erreurs=erreurs, valeurs=valeurs), 400

        db.ajouter_message(
            valeurs["nom"].strip(),
            valeurs["email"].strip(),
            valeurs.get("sujet", "").strip(),
            valeurs["message"].strip(),
        )
        flash("Merci, votre message a bien été envoyé.", "succes")
        # Au rafraîchissement, le navigateur recharge le GET sans renvoyer le message.
        return redirect(url_for("pages.contact"))

    # GET : formulaire vide
    return render_template("contact.html", erreurs={}, valeurs={})
