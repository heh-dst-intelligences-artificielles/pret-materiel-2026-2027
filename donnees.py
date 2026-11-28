"""Lecture et écriture des données de l'application."""

import json
from datetime import datetime


FICHIER_DONNEES = "prets.json"

# Champs des prêts qui contiennent une date
CHAMPS_DATES = ["date_pret", "date_retour_prevue", "date_rendu"]


def charger_prets(chemin=FICHIER_DONNEES):
    """Lit le fichier JSON et renvoie un dictionnaire avec "materiel" et "prets"."""
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)
    except FileNotFoundError:
        print("Fichier", chemin, "introuvable, l'application démarre sans données.")
        donnees = {"materiel": [], "prets": []}
    # Dans le fichier, les dates sont au format JJ/MM/AAAA, lisible par Sam (ticket 008)
    for pret in donnees["prets"]:
        for champ in CHAMPS_DATES:
            if pret[champ] is not None:
                une_date = datetime.strptime(pret[champ], "%d/%m/%Y")
                pret[champ] = une_date.strftime("%Y-%m-%d")
    return donnees


def sauvegarder_prets(donnees, chemin=FICHIER_DONNEES):
    """Écrit le dictionnaire dans le fichier JSON, avec des dates lisibles."""
    a_ecrire = {"materiel": donnees["materiel"], "prets": []}
    for pret in donnees["prets"]:
        copie = dict(pret)
        for champ in CHAMPS_DATES:
            if copie[champ] is not None:
                une_date = datetime.strptime(copie[champ], "%Y-%m-%d")
                copie[champ] = une_date.strftime("%d/%m/%Y")
        a_ecrire["prets"].append(copie)
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(a_ecrire, fichier, indent=2, ensure_ascii=False)
