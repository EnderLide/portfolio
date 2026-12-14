"""Construit deux aperçus statiques à partir des réponses de Flask."""
import json
import shutil
from tempfile import TemporaryDirectory
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from bs4 import BeautifulSoup
projet = Path(__file__).resolve().parent
from remplir import remplir
import profil_nathan
from app import create_app
import db

script = """
const params = new URLSearchParams(location.search);
const db = document.getElementById('index-public');
if (db) {
  const contenu = JSON.parse(db.textContent);
  const cle = contenu.type === 'blog' ? 'q' : 'techno';
  const requete = (params.get(cle) || '').trim().toLowerCase();
  const champ = document.getElementById('q');
  if (champ) champ.value = params.get(cle) || '';
  const articles = [...document.querySelectorAll('main article')];
  let total = 0;
  articles.forEach((article, i) => {
    const donnees = contenu.entrees[i];
    const visible = !requete || (cle === 'q'
      ? donnees.toLowerCase().includes(requete)
      : donnees.some(techno => techno.toLowerCase() === requete));
    article.hidden = !visible;
    if (visible) total += 1;
  });
  document.getElementById('aucun-resultat').hidden = total !== 0;
  document.querySelectorAll('.filtres a').forEach(lien => {
    const techno = new URL(lien.href).searchParams.get('techno') || '';
    lien.classList.toggle('active', techno.toLowerCase() === requete);
  });
}
"""

# Chaque export part de données publiques neuves, sans lire les messages du serveur.
def exporter(profil, root):
    root = Path(root)
    sortie = root / "netlify-apercus" / profil
    sortie.mkdir(parents=True, exist_ok=True)
    fichiers = ("style_nathan.css", "gaine.js") if profil == "nathan" else ("style.css", "photo.jpg")
    (sortie / "static").mkdir()
    for nom in fichiers:
        shutil.copy(projet / "static" / nom, sortie / "static")
    (sortie / "static/apercu.js").write_text(script, encoding="utf-8")
    (sortie / "static/apercu.css").write_text("[hidden] {display: none !important;}\n", encoding="utf-8")
    base = str(root / (profil + ".sqlite"))
    app = create_app({
        "TESTING": True, "ARTICLES_PAR_PAGE": 10000, "PORTFOLIO_PROFIL": profil,
        "BASE_DE_DONNEES": base,
    })
    with app.app_context(), app.test_client() as client:
        db.init_db()
        if profil == "nathan":
            n = profil_nathan
            remplir(base, n.PROFIL, n.EXPERIENCES, n.COMPETENCES, n.PROJETS, n.ARTICLES)
        else:
            remplir(base)
        projets = db.lister_projets()
        articles = db.lister_articles()
        urls = [
            "/", "/cv", "/projets", "/blog", "/contact",
            *("/projets/" + p["slug"] for p in projets),
            *("/blog/" + a["slug"] for a in articles),
        ]
        for url in urls:
            reponse = client.get(url)
            assert reponse.status_code == 200, (profil, url)
            page = BeautifulSoup(reponse.get_data(as_text=True), "html.parser")
            for a in page.find_all("a", href="/admin/connexion"):
                sibling = a.previous_sibling
                if sibling and str(sibling).strip() == "·":
                    sibling.extract()
                a.decompose()
            if url == "/cv":
                # L'export est statique. J'enregistre une copie JSON du CV pour éviter un lien cassé.
                (sortie / "cv.json").write_bytes(client.get("/api/cv").data)
                lien = page.find("a", href="/api/cv")
                lien["href"] = "/cv.json"
                lien.string = "Télécharger le CV en JSON"
            if url == "/contact":
                form = page.select_one("main form")
                form.clear()
                note = page.new_tag("p")
                note.string = "Le formulaire de contact est disponible dans la version Flask du portfolio."
                if profil == "nathan":
                    note.string = "Une question sur une étude ou sur mon parcours ?"
                    lien = page.new_tag("a", href="https://nmeric01.pythonanywhere.com/contact")
                    lien["class"] = "bouton"
                    lien.string = "Ouvrir mon formulaire de contact →"
                    form.insert_after(lien)
                form.replace_with(note)

            if url in {"/blog", "/projets"}:
                donnees = ({"type": "blog", "entrees": [a["titre"] + "\n" + a["contenu"] for a in articles]}
                           if url == "/blog" else {"type": "projets", "entrees": [p["technologies"] for p in projets]})
                assert len(page.select("main article")) == len(donnees["entrees"])
                note = page.new_tag("p", id="aucun-resultat", hidden="")
                note.string = "Aucun résultat."
                page.main.append(note)
                donnees_tag = page.new_tag("script", id="index-public", type="application/json")
                donnees_tag.string = json.dumps(donnees, ensure_ascii=False).replace("<", "\\u003c")
                page.body.append(donnees_tag)
                page.body.append(page.new_tag("script", src="/static/apercu.js", defer=""))
                page.head.append(page.new_tag("link", rel="stylesheet", href="/static/apercu.css"))
            for tag in page.find_all(["a", "form"]):
                attendu = "href" if tag.name == "a" else "action"
                adresse = tag.get(attendu, "")
                if adresse.startswith("/") and not adresse.startswith("//"):
                    chemin, sep, recherche = adresse.partition("?")
                    if chemin in urls and chemin != "/":
                        tag[attendu] = chemin + "/" + sep + recherche

            cible = sortie / url.strip("/") / "index.html"
            cible.parent.mkdir(parents=True, exist_ok=True)
            cible.write_text(str(page), encoding="utf-8")

    destination = projet / "exports"
    destination.mkdir(exist_ok=True)
    with ZipFile(destination / f"Portfolio_{profil}_Netlify.zip", "w", ZIP_DEFLATED) as archive:
        for fichier in sorted(sortie.rglob("*")):
            if fichier.is_file():
                archive.write(fichier, fichier.relative_to(sortie))
    print(profil, len(urls), "pages publiques exportées")


if __name__ == "__main__":
    with TemporaryDirectory() as dossier:
        for nom in ("nathan", "raphael"):
            exporter(nom, dossier)
