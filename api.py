"""Étape 6 — L'API JSON (adresse /api/...).

Les mêmes données que les pages, mais en JSON : un autre programme (une
application mobile, un script Python avec requests, le site d'un ami…)
peut les lire sans analyser du HTML. jsonify(objet) transforme un dict ou
une liste Python en réponse JSON.

Essayez dans le navigateur :  http://127.0.0.1:5000/api/profil
ou en Python :
    import requests
    print(requests.get("http://127.0.0.1:5000/api/projets").json())

La première route est écrite : elle sert de modèle.
"""
from flask import Blueprint, jsonify, request, url_for

import db
from outils import extraire_resume

api = Blueprint("api", __name__)

@api.route("/profil")
def profil():
    le_profil = db.lire_profil()
    if le_profil is None:
        return jsonify({"erreur": "profil introuvable"}), 404
    return jsonify(le_profil)

@api.route("/projets")
def projets():
    """Liste les projets, avec un filtre facultatif."""
    # Je réutilise le même filtre que sur la page HTML des projets.
    techno = request.args.get("techno")
    return jsonify(db.lister_projets(techno=techno))


@api.route("/projets/<slug>")
def projet(slug):
    """Renvoie un projet par son slug."""
    # Un programme reçoit aussi les erreurs en JSON, avec le code HTTP adapté.
    le_projet = db.projet_par_slug(slug)
    if le_projet is None:
        return jsonify({"erreur": "projet introuvable"}), 404
    return jsonify(le_projet)


@api.route("/articles")
def articles():
    """Liste les articles publiés avec leurs résumés."""
    # Je choisis les champs renvoyés : un résumé et un lien vers l'article complet.
    resultat = []
    for a in db.lister_articles():          # publiés seulement par défaut
        resultat.append({
            "titre": a["titre"],
            "slug": a["slug"],
            "cree_le": a["cree_le"],
            "resume": extraire_resume(a["contenu"]),
            "url": url_for("pages.article", slug=a["slug"], _external=True),
        })
    return jsonify(resultat)


@api.route("/cv")
def cv():
    """Présente les données du CV en JSON."""
    return jsonify({
        "profil": db.lire_profil(),
        "experiences": db.lister_experiences("pro"),
        "formations": db.lister_experiences("formation"),
        "competences": db.competences_par_categorie(),
    })
