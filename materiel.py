"""Fonctions liées au matériel."""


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
