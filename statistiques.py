"""Calcul et affichage des statistiques."""

from datetime import datetime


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
