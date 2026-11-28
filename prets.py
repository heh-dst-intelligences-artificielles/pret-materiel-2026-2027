"""Fonctions liées aux prêts."""

from datetime import timedelta

import dates
import materiel


def matricule_valide(matricule):
    """Vérifie le format X26-0101 d'un matricule."""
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
    if not materiel.materiel_libre(donnees, code):
        print("Le matériel", code, "n'est pas disponible.")
        return None
    objet = materiel.trouver_materiel(donnees["materiel"], code)
    retour = dates.calculer_date_retour(objet["categorie"], aujourd_hui)
    pret = {
        "id": nouvel_id(donnees["prets"]),
        "code": code,
        "matricule": matricule,
        "emprunteur": emprunteur,
        "date_pret": dates.date_vers_texte(aujourd_hui),
        "date_retour_prevue": dates.date_vers_texte(retour),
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
                objet = materiel.trouver_materiel(donnees["materiel"], pret["code"])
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


def prets_en_retard(liste_prets, aujourd_hui):
    """Renvoie les prêts non rendus dont la date de retour est dépassée."""
    resultat = []
    for pret in liste_prets:
        if pret["rendu"]:
            continue
        date_retour = dates.texte_vers_date(pret["date_retour_prevue"])
        while not dates.est_jour_ouvrable(date_retour):
            date_retour = date_retour + timedelta(days=1)
        jour = date_retour + timedelta(days=1)
        while jour <= aujourd_hui:
            if dates.est_jour_ouvrable(jour):
                resultat.append(pret)
                break
            jour = jour + timedelta(days=1)
    return resultat
