# Fonctions de l'application de prêt de matériel du labo.
# Tout ce qui n'est pas le menu se trouve dans ce fichier.

import json
from datetime import date, datetime, timedelta

FICHIER_DONNEES = "prets.json"

# Durée d'un prêt, en jours, selon la catégorie du matériel
DUREES = {
    "arduino": 14,
    "capteur": 14,
    "cable": 7,
    "outil": 3,
}


# ---------- Lecture et écriture du fichier JSON ----------

def charger_prets(chemin=FICHIER_DONNEES):
    """Lit le fichier JSON et renvoie un dictionnaire avec "materiel" et "prets"."""
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)
    except FileNotFoundError:
        print("Fichier", chemin, "introuvable, l'application démarre sans données.")
        donnees = {"materiel": [], "prets": []}
    return donnees


def sauvegarder_prets(donnees, chemin=FICHIER_DONNEES):
    """Écrit le dictionnaire dans le fichier JSON."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=2, ensure_ascii=False)


# ---------- Dates ----------

def texte_vers_date(texte):
    """Transforme "2026-11-03" en objet date."""
    return datetime.strptime(texte, "%Y-%m-%d").date()


def date_vers_texte(une_date):
    """Transforme un objet date en "2026-11-03"."""
    return une_date.strftime("%Y-%m-%d")


def calculer_date_retour(categorie, date_pret):
    """Renvoie la date de retour prévue d'un prêt.

    La durée dépend de la catégorie. Si la date tombe un samedi ou un
    dimanche, le retour est reporté au lundi suivant.
    """
    if categorie in DUREES:
        duree = DUREES[categorie]
    else:
        duree = 7
    retour = date_pret + timedelta(days=duree)
    # weekday() vaut 5 pour samedi et 6 pour dimanche
    if retour.weekday() == 5:
        retour = retour + timedelta(days=2)
    elif retour.weekday() == 6:
        retour = retour + timedelta(days=1)
    return retour


def calculer_retard(pret, aujourd_hui):
    """Renvoie le nombre de jours de retard d'un prêt."""
    prevue = datetime.strptime(pret["date_retour_prevue"], "%Y-%m-%d").date()
    difference = aujourd_hui - prevue
    return difference.days


# ---------- Matériel ----------

def trouver_materiel(liste_materiel, code):
    """Renvoie le matériel qui porte ce code, ou None."""
    for objet in liste_materiel:
        if objet["code"] == code:
            return objet
    return None


def chercher_materiel(liste_materiel, mot):
    """Renvoie la liste du matériel dont le nom contient le mot cherché."""
    resultats = []
    for objet in liste_materiel:
        if mot in objet["nom"]:
            resultats.append(objet)
    return resultats


def materiel_libre(donnees, code):
    """Vrai si le matériel existe, n'est pas cassé et n'est pas déjà prêté."""
    objet = trouver_materiel(donnees["materiel"], code)
    if objet is None:
        return False
    if objet["etat"] == "casse":
        return False
    for pret in donnees["prets"]:
        if pret["code"] == code and pret["rendu"] == False:
            return False
    return True


def afficher_materiel(liste_materiel):
    print("-" * 60)
    print("CODE      CATÉGORIE  ÉTAT   NOM")
    print("-" * 60)
    for objet in liste_materiel:
        print(objet["code"].ljust(10) + objet["categorie"].ljust(11)
              + objet["etat"].ljust(7) + objet["nom"])
    print("-" * 60)
    print(len(liste_materiel), "objet(s)")


# ---------- Prêts ----------

def matricule_valide(matricule):
    """Un matricule a la forme X26-0101 : une lettre majuscule, deux
    chiffres, un tiret et quatre chiffres."""
    if len(matricule) != 8:
        return False
    if not (matricule[0].isalpha() and matricule[0].isupper()):
        return False
    if not matricule[1:3].isdigit():
        return False
    if matricule[3] != "-":
        return False
    return matricule[4:].isdigit()


def nouvel_id(liste_prets):
    """Renvoie un numéro de prêt qui n'est pas encore utilisé."""
    plus_grand = 0
    for pret in liste_prets:
        if pret["id"] > plus_grand:
            plus_grand = pret["id"]
    return plus_grand + 1


def creer_pret(donnees, code, matricule, emprunteur, aujourd_hui):
    """Ajoute un prêt aux données et le renvoie, ou renvoie None en cas d'erreur."""
    if not matricule_valide(matricule):
        print("Matricule invalide :", matricule)
        return None
    if not materiel_libre(donnees, code):
        print("Le matériel", code, "n'est pas disponible.")
        return None
    objet = trouver_materiel(donnees["materiel"], code)
    retour = calculer_date_retour(objet["categorie"], aujourd_hui)
    pret = {
        "id": nouvel_id(donnees["prets"]),
        "code": code,
        "matricule": matricule,
        "emprunteur": emprunteur,
        "date_pret": date_vers_texte(aujourd_hui),
        "date_retour_prevue": date_vers_texte(retour),
        "rendu": False,
        "date_rendu": None,
    }
    donnees["prets"].append(pret)
    return pret


def rendre_materiel(donnees, id_pret, aujourd_hui, casse=False):
    """Marque un prêt comme rendu. Renvoie True si le prêt a été trouvé."""
    for pret in donnees["prets"]:
        if pret["id"] == id_pret and not pret["rendu"]:
            pret["rendu"] = True
            pret["date_rendu"] = aujourd_hui.strftime("%Y-%m-%d")
            if casse:
                objet = trouver_materiel(donnees["materiel"], pret["code"])
                objet["etat"] = "casse"
            return True
    return False


def prets_en_cours(liste_prets):
    resultat = []
    for pret in liste_prets:
        if pret["rendu"] == False:
            resultat.append(pret)
    return resultat


def prets_d_un_etudiant(liste_prets, matricule):
    """Renvoie tous les prêts d'un étudiant, rendus ou non, dans l'ordre de la liste."""
    resultat = []
    for pret in liste_prets:
        if pret["matricule"] == matricule:
            resultat.append(pret)
    return resultat


def afficher_pret(pret, liste_materiel):
    objet = trouver_materiel(liste_materiel, pret["code"])
    if objet is None:
        nom = "(matériel inconnu)"
    else:
        nom = objet["nom"]
    print("#" + str(pret["id"]), pret["code"], nom)
    print("    emprunté par", pret["emprunteur"], "(" + pret["matricule"] + ")",
          "le", pret["date_pret"])
    print("    retour prévu le", pret["date_retour_prevue"])


# ---------- Statistiques ----------

def statistiques(donnees):
    """Affiche quelques chiffres sur le matériel et les prêts."""
    par_categorie = {}
    for objet in donnees["materiel"]:
        cat = objet["categorie"]
        if cat in par_categorie:
            par_categorie[cat] = par_categorie[cat] + 1
        else:
            par_categorie[cat] = 1
    print("Matériel par catégorie :")
    for cat in par_categorie:
        print("  ", cat, ":", par_categorie[cat])

    casses = 0
    for objet in donnees["materiel"]:
        if objet["etat"] == "casse":
            casses = casses + 1
    print("Matériel cassé :", casses)

    en_cours = 0
    for pret in donnees["prets"]:
        if not pret["rendu"]:
            en_cours = en_cours + 1
    print("Prêts en cours :", en_cours)
    print("Prêts au total :", len(donnees["prets"]))

    # durée moyenne des prêts déjà rendus, en jours
    total = 0
    nombre = 0
    for pret in donnees["prets"]:
        if pret["rendu"]:
            debut = datetime.strptime(pret["date_pret"], "%Y-%m-%d").date()
            fin = datetime.strptime(pret["date_rendu"], "%Y-%m-%d").date()
            total = total + (fin - debut).days
            nombre = nombre + 1
    if nombre > 0:
        print("Durée moyenne d'un prêt rendu :", round(total / nombre, 1), "jours")


def date_du_jour():
    return date.today()
