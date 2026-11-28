"""Fonctions de conversion et de calcul des dates."""

from datetime import date, datetime, timedelta


DUREES = {
    "arduino": 14,
    "capteur": 14,
    "cable": 7,
    "outil": 3,
}

JOURS_DE_FERMETURE = [
    ("2026-11-02", "2026-11-02"),
    ("2026-11-11", "2026-11-11"),
    ("2026-12-21", "2027-01-01"),
    ("2027-02-15", "2027-02-19"),
    ("2027-04-05", "2027-04-16"),
    ("2027-05-06", "2027-05-06"),
    ("2027-05-07", "2027-05-07"),
    ("2027-05-17", "2027-05-17"),
]


def texte_vers_date(texte):
    """Transforme "2026-11-03" en objet date."""
    return datetime.strptime(texte, "%Y-%m-%d").date()


def date_vers_texte(une_date):
    """Transforme un objet date en "2026-11-03"."""
    return une_date.strftime("%Y-%m-%d")


def calculer_date_retour(categorie, date_pret):
    """Renvoie la date de retour prévue d'un prêt."""
    if categorie in DUREES:
        duree = DUREES[categorie]
    else:
        duree = 7
    retour = date_pret + timedelta(days=duree)
    if retour.weekday() == 5:
        retour = retour + timedelta(days=2)
    elif retour.weekday() == 6:
        retour = retour + timedelta(days=1)
    return retour


def calculer_retard(pret, aujourd_hui):
    """Renvoie le nombre de jours de retard d'un prêt."""
    prevue = texte_vers_date(pret["date_retour_prevue"])
    difference = aujourd_hui - prevue
    return difference.days


def est_jour_ouvrable(une_date):
    """Renvoie vrai si le laboratoire est ouvert ce jour-là."""
    if une_date.weekday() >= 5:
        return False
    for debut, fin in JOURS_DE_FERMETURE:
        if texte_vers_date(debut) <= une_date <= texte_vers_date(fin):
            return False
    return True


def date_du_jour():
    return date.today()
