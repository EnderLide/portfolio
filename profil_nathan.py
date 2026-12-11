"""Données publiques du portfolio de Nathan. Le formulaire gère le contact."""

PROFIL = {
    "nom": "Nathan Méric",
    "titre": "Apprenti ingénieur en génie climatique",
    "bio": "Je suis en cycle ingénieur GTEE à l’INSA Strasbourg et en alternance "
           "chez EIMI. En bureau d’études, je travaille sur le dimensionnement "
           "des installations CVC et sur les outils qui aident à fiabiliser les calculs.",
    "email": "",
    "ville": "Strasbourg",
    "github": "https://github.com/nathanmeric",
    "linkedin": None,
}

EXPERIENCES = [
    ("pro", "Apprenti ingénieur en génie climatique", "Groupe EIMI", "Strasbourg",
     "2026-08", None, "Études d’exécution CVC, bilans et dimensionnements aérauliques "
     "et hydrauliques, notes de calcul et consultations fournisseurs."),
    ("pro", "Alternant en génie climatique", "Kalitec", "Bordeaux",
     "2025-09", "2026-08", "Dimensionnements de ventilation et de traitement d’air, "
     "calculs de pertes de charge et suivi des documents techniques."),
    ("formation", "Cycle ingénieur GTEE", "INSA Strasbourg", "Strasbourg",
     "2026-08", None, "Génie thermique, énergétique et environnement, par apprentissage."),
]

# Le niveau est une autoévaluation sur l'échelle de 1 à 5 du kit.
COMPETENCES = [
    ("Dimensionnement aéraulique et hydraulique", "Génie climatique", 4),
    ("Traitement d’air et bilans thermiques", "Génie climatique", 4),
    ("Excel et VBA", "Outils", 4),
    ("Python et Flask", "Outils", 2),
    ("Anglais (B2)", "Langues", 4),
]

PROJETS = [
    ("Portfolio Flask", "portfolio-flask",
     "Un site dynamique pour présenter mon parcours et mes projets.",
     "Pour ce projet de programmation à l’INSA, on a utilisé Flask pour les routes "
     "et SQLite pour conserver les données.\n\n"
     "Le site donne accès au CV, au blog, aux projets et au formulaire de contact.",
     "Python, Flask, SQLite, HTML", None, None, "2026-12"),
    ("Pré-dimensionnement CVC d’un logement", "predimensionnement-logement",
     "Étude des besoins en chauffage, ventilation et eau sanitaire d’un appartement.",
     "Dans ce projet à l’INSA, j’ai travaillé sur un appartement au rez-de-chaussée. "
     "Il fallait choisir les systèmes puis passer du schéma de principe aux premiers "
     "diamètres des réseaux.",
     "CVC, Excel", None, None, "2026-12"),
    ("CVC Studio", "cvc-studio",
     "Projet d’outil pour centraliser les calculs et les données d’une étude CVC.",
     "Je développe un outil pour réunir les données d’une affaire et les calculs "
     "qui vont avec, notamment autour des centrales de traitement d’air. Le travail "
     "porte aussi sur la façon de retrouver les hypothèses au moment de sortir une note.",
     "Python, Excel, CVC", None, None, "2026-11"),
]

ARTICLES = [
    ("Ce que je vérifie avant de choisir une CTA", "verifier-choix-cta",
     "Je commence par le débit et les conditions d’air en été et en hiver. "
     "Ensuite, je vérifie ce qu’on demande à chaque batterie et je recoupe "
     "les hypothèses avec les données du fournisseur.\n\n"
     "Quand une puissance paraît bizarre, je reviens aux unités et je vérifie "
     "qu’on compare bien les mêmes points de fonctionnement.",
     1, "2026-12-11 08:00"),
    ("Comment les données arrivent sur mon portfolio", "donnees-portfolio",
     "Sur la page des projets, Flask récupère le filtre dans l’URL. Les fonctions "
     "dans db.py lisent les données SQLite et renvoient les projets à afficher.\n\n"
     "L’API JSON utilise les mêmes données. Quand j’ajoute un projet dans l’admin, "
     "je peux le vérifier sur la page publique et dans l’API sans le saisir deux fois.",
     1, "2026-12-11 08:00"),
]
