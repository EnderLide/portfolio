"""Section 10 : gestion des projets et recherche dans le blog."""
import db

PROJET = {
    "titre": "Étude thermique",
    "resume": "Calcul des besoins.",
    "description": "Un exemple de note de calcul.",
    "technologies": "Python,  Excel, ",
    "lien_code": "https://exemple.fr/code",
    "lien_demo": "",
    "date": "2026-12",
}


def test_projet_creation_modification_suppression(client_admin, client):
    assert client_admin.get("/admin/projets/nouveau").status_code == 200
    assert client_admin.post("/admin/projets/nouveau", data=PROJET).status_code == 302

    projet = client.get("/api/projets/etude-thermique").get_json()
    assert projet["technologies"] == ["Python", "Excel"]
    assert projet["lien_demo"] is None
    assert client.get("/projets/etude-thermique").status_code == 200

    id_projet = projet["id"]
    edition = f"/admin/projets/{id_projet}/modifier"
    assert "Calcul des besoins." in client_admin.get(edition).get_data(as_text=True)
    assert client_admin.post(edition, data=dict(PROJET, titre="Titre changé")).status_code == 302
    assert client.get("/api/projets/etude-thermique").get_json()["titre"] == "Titre changé"

    suppression = f"/admin/projets/{id_projet}/supprimer"
    assert client_admin.get(suppression).status_code == 405
    assert client_admin.post(suppression).status_code == 302
    assert client.get("/projets/etude-thermique").status_code == 404
    assert client_admin.post(suppression).status_code == 404
    assert client_admin.get(edition).status_code == 404


def test_projets_proteges_par_la_session(client):
    assert client.get("/admin/projets").status_code == 302
    assert client.post("/admin/projets/nouveau", data=PROJET).status_code == 302
    assert client.post("/admin/projets/1/modifier", data=PROJET).status_code == 302
    assert client.post("/admin/projets/1/supprimer").status_code == 302
    assert client.get("/projets/projet-un").status_code == 200
    assert client.get("/projets/etude-thermique").status_code == 404


def test_projet_formulaire_invalide(client_admin):
    reponse = client_admin.post(
        "/admin/projets/nouveau",
        data=dict(PROJET, titre=" ", date="2026-13", lien_demo="javascript:void(0)"),
    )
    assert reponse.status_code == 400
    html = reponse.get_data(as_text=True)
    assert "Ce champ est obligatoire." in html
    assert "Indiquez un mois" in html
    assert "Indiquez une URL complète" in html
    assert "Calcul des besoins." in html
    assert len(db.lister_projets()) == 4


def test_projets_meme_titre(client_admin):
    for _ in range(2):
        assert client_admin.post("/admin/projets/nouveau", data=PROJET).status_code == 302
    assert db.projet_par_slug("etude-thermique")
    assert db.projet_par_slug("etude-thermique-2")


def test_recherche_blog_titre_contenu_et_brouillons(client):
    db.creer_article("Initiation SQL", "Exemple des opérateurs.", True)
    db.creer_article("Les requêtes", "Exemple avec SQL.", True)
    db.creer_article("Brouillon SQL", "Toujours privé.", False)
    html = client.get("/blog", query_string={"q": "sql"}).get_data(as_text=True)
    assert "Initiation SQL" in html
    assert "Les requêtes" in html
    assert "Brouillon SQL" not in html
    assert "Article 1</a>" not in html


def test_recherche_blog_pagination(client):
    premier = client.get("/blog?q=Article").get_data(as_text=True)
    assert "Page 1 / 2" in premier
    assert 'href="/blog?page=2&amp;q=Article"' in premier
    second = client.get("/blog?page=2&q=Article").get_data(as_text=True)
    assert "Page 2 / 2" in second
    assert "Article 1</a>" in second
    assert "Article 7</a>" not in second


def test_recherche_blog_caracteres_speciaux(client):
    db.creer_article("Gain de 10%_test!", "Une démonstration.", True)
    html = client.get("/blog", query_string={"q": "%_test!"}).get_data(as_text=True)
    assert "Gain de 10%_test!" in html
    for recherche in ("introuvable", "l'inconnu"):
        reponse = client.get("/blog", query_string={"q": recherche})
        assert reponse.status_code == 200
        assert "Aucun article ne correspond" in reponse.get_data(as_text=True)
