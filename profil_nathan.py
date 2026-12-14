"""Données publiques du portfolio de Nathan. Le formulaire gère le contact."""

PROFIL = {
    "nom": "Nathan Méric",
    "titre": "Apprenti ingénieur en génie climatique",
    "bio": "Chez EIMI à Strasbourg, je travaille sur les études d’exécution en chauffage, ventilation et climatisation. "
           "Je passe du plan aux calculs de réseau, puis aux échanges avec les fournisseurs. Je développe aussi mes propres outils pour automatiser les vérifications que je refais d’une affaire à l’autre.",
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
     "2026-08", None, "Après un BUT Génie civil – Construction durable, parcours RAPEB, à l’IUT Paul Sabatier de Toulouse, je poursuis ma formation en génie thermique, énergétique et environnement."),
]

# Le niveau est une autoévaluation sur l'échelle de 1 à 5 du kit.
COMPETENCES = [
    ("Dimensionnement aéraulique et hydraulique", "Génie climatique", 4),
    ("Traitement d’air et bilans thermiques", "Génie climatique", 4),
    ("Excel et VBA", "Outils", 4),
    ("Python et Flask", "Outils", 2),
    ("Anglais (B2)", "Langues", 4),
]

# Chaque fiche contient un résumé pour la carte et un texte plus long pour la page de détail.
# Le slug reste stable, même si je reformule le titre plus tard.
PROJETS = [
    ("Ventilation en rénovation", "ventilation-renovation",
     "Reprendre un réseau existant et vérifier ce qu’on peut conserver.",
     "Chez Kalitec, j’ai travaillé sur le dimensionnement de réseaux de ventilation et d’extraction. "
     "Je partais des débits demandés dans les locaux pour remonter, tronçon par tronçon, jusqu’au ventilateur.\n\n"
     "Une gaine existante peut permettre de gagner du temps sur chantier. Avant de la conserver, "
     "je recoupe les débits avec sa section, puis je vérifie les vitesses et les pertes de charge. "
     "Je regarde aussi les changements de direction et de section, qui ajoutent des pertes au réseau.",
     "Aéraulique, Excel", None, None, "2026-08"),
    ("CVC Studio", "cvc-studio",
     "Réunir les hypothèses, les calculs et les notes d’une affaire dans un même outil.",
     "Quand une hypothèse change, le plus long est souvent de retrouver tous les tableaux qui en dépendent. "
     "C’est ce qui m’a donné envie de développer CVC Studio, un projet personnel encore en cours.\n\n"
     "Je travaille notamment sur le traitement d’air. Mon objectif est de saisir une fois les conditions "
     "de fonctionnement, de pouvoir les modifier et de retrouver dans la note de calcul les valeurs "
     "qui ont servi au dimensionnement.",
     "Python, Excel, Automatisation", None, None, "2026-11"),
    ("Suivi d’affaires sur Excel", "suivi-affaires-vba",
     "Suivre les documents à produire, les retours et les changements d’indice.",
     "En études d’exécution, un plan peut évoluer pendant qu’une note de calcul est en cours de vérification. "
     "Il faut pouvoir retrouver la version qui a servi de base et savoir ce qu’il reste à mettre à jour.\n\n"
     "Je travaille sur un suivi sous Excel et VBA pour regrouper les références, les indices et l’état des documents. "
     "Le but est de repérer rapidement les points en attente avant une diffusion.",
     "Excel, VBA, Automatisation", None, None, "2026-11"),
    ("Sélection d’une CTA", "selection-cta",
     "Comparer les besoins d’été et d’hiver avec les performances annoncées par le fabricant.",
     "Quand je reçois une sélection de centrale de traitement d’air, je commence par vérifier le débit, "
     "la part d’air neuf et les températures d’entrée et de sortie. Ensuite, je suis le parcours de l’air, "
     "de la récupération jusqu’aux batteries.\n\n"
     "Sur une batterie froide, la température seule ne suffit pas si l’air se déshumidifie. "
     "Je regarde aussi l’humidité et la variation d’enthalpie. Je peux alors comparer ma puissance totale "
     "à celle de la fiche fournisseur, à conditions identiques.\n\n"
     "Quand les valeurs s’écartent, je précise au fournisseur le point de fonctionnement à reprendre dans sa sélection.",
     "Traitement d’air, Excel", None, None, "2026-12"),
    ("Réseaux d’eau glacée", "reseaux-eau-glacee",
     "Trouver le circuit qui demande le plus de pression pour choisir une pompe.",
     "Je pars du schéma hydraulique et je repère les équipements alimentés par chaque tronçon. "
     "Je déduis les débits des puissances et de l’écart de température entre le départ et le retour.\n\n"
     "Je compare ensuite plusieurs trajets aller-retour en additionnant les pertes de charge des tubes, "
     "des coudes, des vannes et des équipements traversés. Un circuit court avec un échangeur très résistant "
     "peut demander plus de pression qu’un circuit plus long.\n\n"
     "Pour consulter le fournisseur, je retiens le débit de fonctionnement de la pompe et la hauteur "
     "manométrique nécessaire sur le circuit le plus défavorisé.",
     "Hydraulique, Excel", None, None, "2026-12"),
    ("Ventilation en salle propre", "ventilation-salle-propre",
     "Revoir le bilan d’air d’une zone industrielle après le déplacement d’un équipement.",
     "Quand une machine change de zone, son extraction peut changer de local avec elle. "
     "Je reprends donc le bilan des deux pièces et je repère les passages d’air entre les locaux.\n\n"
     "Je compare le soufflage, la reprise et les extractions spécifiques. L’écart me donne le débit "
     "qui doit transiter vers les autres volumes ou en provenir. Le sens de circulation recherché "
     "dépend de la cascade de pression prévue pour la zone.\n\n"
     "Je reporte ensuite les modifications sur le schéma de principe et je vérifie les conséquences "
     "sur les terminaux et la centrale de traitement d’air.",
     "Aéraulique, Traitement d’air", None, None, "2026-12"),
]

ARTICLES = [
    ("Ce que je vérifie avant de choisir une CTA", "verifier-choix-cta",
     "Je commence par le débit et les conditions d’air en été et en hiver. "
     "Ensuite, je vérifie ce qu’on demande à chaque batterie et je recoupe "
     "les hypothèses avec les données du fournisseur.\n\n"
     "Quand une puissance paraît bizarre, je reviens aux unités et je vérifie "
     "qu’on compare bien les mêmes points de fonctionnement.",
     1, "2026-12-11 08:00"),
    ("Pourquoi le circuit le plus long ne suffit pas", "circuit-defavorise",
     "Sur le plan, j’ai vite fait de regarder le terminal le plus éloigné de la pompe. "
     "Mais si une autre branche traverse un échangeur et une vanne qui freinent beaucoup l’eau, "
     "elle peut être plus défavorisée.\n\n"
     "Je trace donc chaque trajet complet, aller et retour. Dans mon tableau, je sépare les pertes des tubes, "
     "les singularités et les équipements. Je compare les totaux de chaque trajet au débit prévu. "
     "Additionner toutes les branches en parallèle reviendrait à faire passer l’eau par des chemins "
     "qu’elle ne parcourt jamais à la suite.",
     1, "2026-12-14 11:00"),
    ("Du débit à la vitesse dans une gaine", "vitesse-dans-une-gaine",
     "Sur l’exemple de l’accueil, la gaine fait 500 × 250 mm. Je convertis les dimensions en mètres. "
     "La section vaut 0,50 × 0,25 = 0,125 m². Un débit de 1 800 m³/h correspond à 0,50 m³/s. "
     "En divisant le débit par la section, j’obtiens une vitesse moyenne de 4 m/s.\n\n"
     "Si le débit double dans cette même gaine, la vitesse passe à 8 m/s. "
     "Pour retenir une dimension sur un chantier, il reste aussi à vérifier le bruit, "
     "les pertes de charge et la place disponible.",
     1, "2026-12-14 12:00"),
]
