"""Remplit la base avec le contenu du portfolio de Raphaël Lallement.

Pour (re)remplir la base avec ces données :

    python remplir.py

Ce script efface le contenu des tables avant de les remplir : on peut
le relancer autant de fois que l'on veut. Il n'efface PAS le compte
administrateur.

(Seule la commande  flask --app app init-db  efface tout, y compris le
compte administrateur : il faudrait alors refaire creer-admin.)

Les listes ci-dessous sont écrites de la plus récente à la plus ancienne.
Le site les trie de toute façon tout seul, par date décroissante (ORDER BY
dans db.py) : ce sont les DATES qui décident de l'ordre d'affichage.
"""
import sqlite3

from config import Config

PROFIL = {
    "nom": "Raphaël Lallement",
    "titre": "Futur élève ingénieur en alternance — Génie thermique, énergétique et environnement",
    "bio": "Après deux années de classes préparatoires MPSI/PSI, je suis admis "
           "à l'INSA de Strasbourg et je poursuis mes études par la voie de "
           "l'alternance en génie thermique, énergétique et environnement. "
           "Je recherche une entreprise pour développer mes compétences "
           "techniques, mon sens de l'innovation et préparer mon insertion "
           "professionnelle.",
    "email": "raphaellallement6@gmail.com",
    "ville": "Barr",
    "github": None,
    "linkedin": None,
}

# (categorie, titre, organisation, lieu, debut, fin, description)
# Du plus récent au plus ancien. fin = None : en cours.
EXPERIENCES = [
    # --- Expériences professionnelles ---
    ("pro", "Projet d'ingénierie : modélisation et optimisation d'une bouée houlomotrice pendulaire",
     "CPGE — Lycée Albert Schweitzer", "Mulhouse", "2026-01", "2026-06",
     "Étude de la conversion de l'énergie de la houle en électricité par la "
     "modélisation dynamique d'un système à bouée pendulaire. Conception et "
     "réalisation d'une maquette expérimentale pour analyser les performances "
     "du convertisseur."),
    ("pro", "Artificier pour spectacles pyrotechniques", "Brezac", "France",
     "2025-07", "2025-08",
     "Participation à la mise en place et au tir de spectacles pyrotechniques."),
    ("pro", "Emploi saisonnier — vente et restauration", "Europa-Park",
     "Rust (Allemagne)", "2023-07", "2026-10",
     "Travail en équipe dans des environnements à forte affluence, "
     "multiculturels et internationaux. Service client en restauration et en vente."),
    # --- Formations ---
    ("formation", "Cycle ingénieur en alternance — Génie thermique, énergétique et environnement",
     "INSA Strasbourg", "Strasbourg", "2026-09", None,
     "Formation d'ingénieur par la voie de l'alternance."),
    ("formation", "Classes préparatoires aux grandes écoles (MPSI / PSI)",
     "Lycée Albert Schweitzer", "Mulhouse", "2024-09", "2026-06",
     "Mathématiques, physique et sciences de l'ingénieur."),
    ("formation", "Baccalauréat général — mention bien",
     "Lycée Jean-Baptiste Schwilgué", "Sélestat", "2021-09", "2024-06",
     "Spécialités mathématiques, physique-chimie, numérique et sciences "
     "informatiques ; option mathématiques expertes en terminale."),
]

# (nom, categorie, niveau de 1 à 5)
# Le site classe chaque catégorie du niveau le plus haut au plus bas.
COMPETENCES = [
    ("Français", "Langues", 5), ("Anglais", "Langues", 4), ("Allemand", "Langues", 3),
    ("Python", "Outils", 4), ("SQL", "Outils", 3),
    ("Flask", "Outils", 2), ("Git", "Outils", 2),
    ("Autonomie", "Savoir-être", 4),
    ("Capacité d'adaptation", "Savoir-être", 5),
    ("Sens du contact", "Savoir-être", 5),
    ("Leadership", "Savoir-être", 3),
    ("Travail en équipe", "Savoir-être", 5),
    ("Rigueur", "Savoir-être", 4),
    ("Dépassement de soi", "Savoir-être", 5),
    ("Soif d'apprendre et d'entreprendre", "Savoir-être", 4),
]

# (titre, slug, resume, description, technologies, lien_code, lien_demo, date)
# Du plus récent au plus ancien.
PROJETS = [
    ("Mon portfolio", "mon-portfolio",
     "Ce site : un portfolio écrit en Python avec Flask et SQLite, avec blog, "
     "administration et API JSON.",
     "Le site que vous lisez. Le serveur est entièrement écrit en Python avec "
     "Flask ; les données (profil, CV, projets, articles, messages) sont "
     "rangées dans une base SQLite. Les pages HTML et la feuille de style ont "
     "été adaptées à mon identité.\n\n"
     "Le site comporte un CV, une liste de projets filtrable par technologie, "
     "un blog paginé, un formulaire de contact et un espace d'administration "
     "protégé par mot de passe, dans lequel j'écris mes articles et je lis "
     "les messages reçus. Une API JSON expose les mêmes données à d'autres "
     "programmes.\n\n"
     "Une attention particulière a été portée à la sécurité : requêtes SQL "
     "paramétrées contre les injections, mot de passe stocké uniquement sous "
     "forme de hachage, session signée par une clé secrète, actions "
     "sensibles réservées aux requêtes POST, redirection après connexion "
     "limitée aux pages internes et champ piège contre les robots dans le "
     "formulaire de contact.\n\n"
     "Le code est organisé en couches, avec un fichier par rôle : les "
     "fonctions utilitaires, l'accès à la base, les pages, l'administration "
     "et l'API. Une série de 88 tests automatiques (pytest) vérifie le bon "
     "fonctionnement de chaque étape.",
     "Python, Flask, SQLite, Jinja, HTML, CSS, pytest, Git", None, None, "2026-12"),
    ("Bouée houlomotrice pendulaire", "bouee-houlomotrice",
     "Modélisation et optimisation d'un système qui convertit l'énergie de "
     "la houle en électricité.",
     "Projet d'ingénierie réalisé en classes préparatoires (2026). Objectif : "
     "étudier comment une bouée flottante peut transformer le mouvement de "
     "la houle en électricité, et chercher comment améliorer cette "
     "conversion.\n\n"
     "Le principe : un pendule est placé dans la bouée. Quand la houle "
     "balance la bouée, le pendule oscille, et ce mouvement peut entraîner "
     "un générateur. Sa fréquence propre doit être proche de celle des "
     "vagues pour que le système réponde bien : c'est tout l'enjeu de "
     "l'optimisation.\n\n"
     "Le travail s'est déroulé en trois temps. D'abord, la modélisation "
     "dynamique du système : mise en équation du mouvement de la bouée et "
     "du pendule, avec les efforts exercés par la houle. Ensuite, la "
     "conception et la réalisation d'une maquette expérimentale, pour "
     "mesurer les performances réelles du convertisseur. Enfin, la "
     "comparaison entre le modèle et l'expérience, qui permet d'identifier "
     "des pistes d'amélioration et les limites technologiques du "
     "dispositif.\n\n"
     "Ce projet m'a appris à relier la théorie (équations, modèles) à la "
     "pratique (maquette, mesures, écarts), et il a confirmé mon envie de "
     "travailler sur les énergies et la transition énergétique.",
     "Modélisation dynamique, Maquette expérimentale, Énergies marines, "
     "Mécanique, Transition énergétique",
     None, None, "2026-06"),
]

# (titre, slug, contenu, publie, cree_le)
# Du plus récent au plus ancien (format "AAAA-MM-JJ HH:MM").
ARTICLES = [
    ("Brouillon : mon alternance", "brouillon-alternance",
     "Article pas encore terminé.", 0, "2026-12-10 10:00"),
    ("Et si la mer alimentait nos maisons ? L'énergie de la houle",
     "energie-de-la-houle",
     "On parle beaucoup du solaire et de l'éolien. On parle beaucoup moins "
     "d'une énergie pourtant immense : celle des vagues. Pendant mon projet "
     "d'ingénierie en classes préparatoires, j'ai travaillé sur une bouée "
     "qui transforme le mouvement de la houle en électricité. Voici ce que "
     "j'en retiens.\n\n"
     "D'où vient l'énergie des vagues ? Du vent, qui souffle sur l'océan "
     "pendant des centaines de kilomètres et transmet peu à peu de l'énergie "
     "à la surface de l'eau. La houle est ensuite capable de voyager très "
     "loin sans presque rien perdre. Sur les côtes atlantiques exposées, un "
     "mètre de front de vague transporte plusieurs dizaines de kilowatts : "
     "c'est une énergie concentrée et assez régulière, plus prévisible que "
     "le vent.\n\n"
     "Comment la capter ? Il existe de nombreuses idées : des flotteurs qui "
     "montent et descendent, des colonnes d'eau qui compriment de l'air, "
     "des structures articulées. Celle que j'ai étudiée est la bouée à "
     "pendule : à l'intérieur d'une bouée flottante, un pendule oscille "
     "quand la houle balance l'ensemble. Ce mouvement entraîne un "
     "générateur, et le tout reste fermé et protégé de l'eau salée.\n\n"
     "Le vrai défi : le réglage. Un pendule a une fréquence propre, comme "
     "une balançoire. S'il est accordé sur la fréquence des vagues, il "
     "oscille largement et récupère beaucoup d'énergie. S'il ne l'est pas, "
     "le rendement s'effondre. Or la houle change tout le temps. "
     "Modéliser le système, puis vérifier le modèle sur une maquette, m'a "
     "montré à quel point les écarts entre la théorie et la réalité sont "
     "instructifs.\n\n"
     "Les obstacles restent nombreux : survivre aux tempêtes, résister à "
     "la corrosion, être entretenu en mer à un coût raisonnable, et "
     "acheminer l'électricité jusqu'à la côte. C'est pour cela que la "
     "filière avance moins vite que l'éolien. Mais chaque progrès sur ces "
     "points rapproche cette énergie d'un usage réel.\n\n"
     "Ce projet m'a donné envie d'aller plus loin. Depuis septembre, je "
     "suis le cycle ingénieur en génie thermique, énergétique et "
     "environnement à l'INSA Strasbourg, en alternance : l'occasion de "
     "travailler sur ces sujets directement en entreprise.", 1,
     "2026-12-08 18:30"),
    ("Ce que j'ai appris sur SQL", "appris-sur-sql",
     "SELECT, INSERT, UPDATE, DELETE : quatre mots suffisent pour commencer.\n\n"
     "Le plus important : ne jamais coller une valeur dans une requête, "
     "toujours utiliser des paramètres.", 1, "2026-11-24 09:15"),
    ("Pourquoi un portfolio ?", "pourquoi-un-portfolio",
     "Un CV tient sur une page. Un portfolio montre ce que l'on sait faire.\n\n"
     "Dans cet article, j'explique comment j'ai conçu ce site, et pourquoi "
     "j'ai choisi d'écrire moi-même le serveur plutôt que d'utiliser un "
     "générateur de site tout prêt.", 1, "2026-11-12 18:30"),
]


def remplir(chemin_bdd):
    bdd = sqlite3.connect(chemin_bdd)
    for table in ("profil", "experiences", "competences", "projets"):
        bdd.execute(f"DELETE FROM {table}")
    bdd.execute(
        "INSERT INTO profil (id, nom, titre, bio, email, ville, github, linkedin) "
        "VALUES (1, :nom, :titre, :bio, :email, :ville, :github, :linkedin)", PROFIL)
    bdd.executemany(
        "INSERT INTO experiences (categorie, titre, organisation, lieu, debut, fin, description) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)", EXPERIENCES)
    bdd.executemany("INSERT INTO competences (nom, categorie, niveau) VALUES (?, ?, ?)",
                    COMPETENCES)
    bdd.executemany(
        "INSERT INTO projets (titre, slug, resume, description, technologies, lien_code, "
        "lien_demo, date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", PROJETS)
    try:
        bdd.execute("DELETE FROM articles")
        bdd.executemany(
            "INSERT INTO articles (titre, slug, contenu, publie, cree_le) VALUES (?, ?, ?, ?, ?)",
            ARTICLES)
    except sqlite3.OperationalError:
        print("Table articles absente (étape 2, schema.sql) : articles non insérés.")
    bdd.commit()
    bdd.close()


if __name__ == "__main__":
    remplir(Config.BASE_DE_DONNEES)
    print(f"Base remplie : {Config.BASE_DE_DONNEES}")