"""Étape 1 — Fonctions utilitaires « pures ».

Aucune de ces fonctions ne touche au web ni à la base de données : elles
reçoivent des valeurs et RENVOIENT un résultat (elles n'affichent rien).
On les teste donc sans lancer le site :

    python -m pytest tests/test_etape1_outils.py

Les deux premières fonctions sont écrites : elles servent de modèle.
"""
import math


MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin",
        "juil.", "août", "sept.", "oct.", "nov.", "déc."]


# --------------------------------------------------------------------------
# Écrites pour vous (modèles)
# --------------------------------------------------------------------------
def temps_de_lecture(texte, mots_par_minute=200):
    """Nombre de minutes pour lire `texte`, arrondi au-dessus, au moins 1.

    >>> temps_de_lecture("un deux trois")
    1
    >>> temps_de_lecture("mot " * 401)
    3
    """

    nb_mots = len(texte.split())
    return max(1, math.ceil(nb_mots / mots_par_minute))


def liste_technologies(chaine):
    """Découpe « Python, Flask ,  SQLite, » en ["Python", "Flask", "SQLite"].

    Les espaces autour des noms et les morceaux vides sont retirés.
    """
    return [morceau.strip() for morceau in chaine.split(",") if morceau.strip()]


# --------------------------------------------------------------------------
# Traitement des entrées et mise en forme
# --------------------------------------------------------------------------
def slugifier(titre):
    """Construit une adresse lisible, même si le titre ne contient que des symboles."""
    accents = {
        "à": "a", "â": "a", "ä": "a",
        "é": "e", "è": "e", "ê": "e", "ë": "e",
        "î": "i", "ï": "i",
        "ô": "o", "ö": "o",
        "ù": "u", "û": "u", "ü": "u",
        "ç": "c", "ÿ": "y",
        "œ": "oe", "æ": "ae",
    }

    # Je remplace les accents, puis je ramène les séparateurs à un seul tiret.
    resultat = ""
    for c in titre.lower():
        c = accents.get(c, c)  # remplace l'accent, ou garde le caractère
        for lettre in c:
            if "a" <= lettre <= "z" or "0" <= lettre <= "9":
                resultat += lettre
            elif resultat and resultat[-1] != "-":
                resultat += "-"

    # Une fois les séparateurs retirés, il peut ne rester aucune lettre ni aucun chiffre.
    return resultat.strip("-") or "sans-titre"

def email_valide(email):
    # Je vérifie la forme de l’adresse. Je ne peux pas savoir ici si la boîte existe.
    if email.count("@") != 1:
        return False
    partie_avant, partie_apres = email.split("@")
    if partie_avant == "" or partie_apres == "":
        return False
    if "." not in partie_apres:
        return False
    if partie_apres.startswith(".") or partie_apres.endswith("."):
        return False
    if any(c.isspace() for c in email):
        return False
    return True


def valider_contact(formulaire):
    """Vérifie le formulaire de contact ; renvoie un dict {champ: message}."""
    # Je peux renvoyer plusieurs erreurs à la fois, une par champ.
    erreurs = {}

    nom = (formulaire.get("nom") or "").strip()
    email = (formulaire.get("email") or "").strip()
    sujet = (formulaire.get("sujet") or "").strip()
    message = (formulaire.get("message") or "").strip()
    if not 2 <= len(nom) <= 100:
        erreurs["nom"] = "Indiquez votre nom (2 à 100 caractères)."
    if not email_valide(email):
        erreurs["email"] = "Adresse électronique invalide."
    if len(sujet) > 150:
        erreurs["sujet"] = "Le sujet ne doit pas dépasser 150 caractères."
    if not 10 <= len(message) <= 2000:
        erreurs["message"] = "Le message doit faire entre 10 et 2000 caractères."
    return erreurs




def formater_periode(debut, fin):

    MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin",
            "juil.", "août", "sept.", "oct.", "nov.", "déc."]

    annee, mois = debut.split("-")
    if mois == "" or mois == "None":
        return False
    mois = int(mois)
    m = MOIS[mois - 1]
    date1 = m + " " + annee

    if fin is None or fin == "" or fin == "None":
        date2 = "aujourd'hui"
    else:
        annee2, mois2 = fin.split("-")
        if mois2 == "" or mois2 == "None":
            return False
        mois2 = int(mois2)
        m = MOIS[mois2 - 1]
        date2 = m + " " + annee2

    return date1 + " – " + date2



def duree(debut, fin, aujourdhui):
    if fin is None or fin == "":
        fin = aujourdhui

    annee1, mois1 = debut.split("-")
    annee2, mois2 = fin.split("-")

    # Nombre total de mois, mois de début et de fin compris
    total = (int(annee2) - int(annee1)) * 12 + (int(mois2) - int(mois1)) + 1

    ans, mois = divmod(total, 12)

    morceaux = []
    if ans > 0:
        morceaux.append(f"{ans} an" + ("s" if ans > 1 else ""))
    if mois > 0:
        morceaux.append(f"{mois} mois")
    return " ".join(morceaux)


def decouper_paragraphes(texte):
    """Découpe un texte en paragraphes (séparés par au moins une ligne vide).

    Dans un paragraphe, les retours à la ligne deviennent des espaces.
    Les paragraphes vides disparaissent.

    >>> decouper_paragraphes("Bonjour\\ntout le monde.\\n\\n\\nSecond.\\n")
    ['Bonjour tout le monde.', 'Second.']
    """
    paragraphes = []
    courant = []

    for ligne in texte.splitlines():
        if ligne.strip() == "":
            if courant:
                paragraphes.append(" ".join(courant))
                courant = []
        else:
            courant.append(ligne.strip())

    # La dernière ligne peut finir sans ligne vide. Je garde aussi ce dernier bloc.
    if courant:
        paragraphes.append(" ".join(courant))

    return paragraphes


def extraire_resume(texte, longueur=160):
    """Début du texte, pour les listes d'articles.

    Si le texte (espaces multiples et retours à la ligne réduits à un seul
    espace) tient en `longueur` caractères, il est renvoyé tel quel. Sinon
    on garde les mots ENTIERS qui tiennent dans `longueur` caractères et on
    ajoute « … » (un seul caractère).

    >>> extraire_resume("Un texte court.")
    'Un texte court.'
    >>> extraire_resume("un deux trois quatre", 12)
    'un deux…'
    """
    texte = " ".join(texte.split())

    if len(texte) <= longueur:
        return texte

    # Je vérifie la longueur avant d’ajouter le mot pour ne pas le couper.
    resume = ""
    for mot in texte.split():
        if resume == "":
            candidat = mot
        else:
            candidat = resume + " " + mot
        if len(candidat) > longueur:
            break
        resume = candidat

    return resume + "…"


def paginer(nb_elements, page, par_page):
    """Calcule la pagination d'une liste de `nb_elements` éléments.

    Renvoie un dict :
      "page"       la page affichée, ramenée entre 1 et nb_pages ;
      "nb_pages"   au moins 1 (une liste vide a une page, vide) ;
      "decalage"   le nombre d'éléments à sauter (OFFSET en SQL) ;
      "precedente" le numéro de la page précédente, ou None ;
      "suivante"   le numéro de la page suivante, ou None.

    >>> paginer(12, 2, 5)
    {'page': 2, 'nb_pages': 3, 'decalage': 5, 'precedente': 1, 'suivante': 3}
    """
    # Même quand la liste est vide, je reste sur la page 1.
    nb_pages = max(1, math.ceil(nb_elements / par_page))
    page = max(1, min(page, nb_pages))
    # À la page 2, je saute une seule page complète, donc je pars de page - 1.
    decalage = (page - 1) * par_page

    precedente = page - 1 if page > 1 else None
    suivante = page + 1 if page < nb_pages else None

    return {
        "page": page,
        "nb_pages": nb_pages,
        "decalage": decalage,
        "precedente": precedente,
        "suivante": suivante,
    }
