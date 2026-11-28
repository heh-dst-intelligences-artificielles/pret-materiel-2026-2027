"""Lecture et écriture des données de l'application."""

import json


FICHIER_DONNEES = "prets.json"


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
