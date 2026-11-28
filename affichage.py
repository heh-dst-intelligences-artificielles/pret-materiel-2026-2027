"""Affichage du matériel et des prêts."""

import materiel


def afficher_materiel(liste_materiel):
    print("-" * 60)
    print("CODE      CATÉGORIE  ÉTAT   NOM")
    print("-" * 60)
    for objet in liste_materiel:
        print(objet["code"].ljust(10) + objet["categorie"].ljust(11)
              + objet["etat"].ljust(7) + objet["nom"])
    print("-" * 60)
    print(len(liste_materiel), "objet(s)")


def afficher_pret(pret, liste_materiel):
    objet = materiel.trouver_materiel(liste_materiel, pret["code"])
    if objet is None:
        nom = "(matériel inconnu)"
    else:
        nom = objet["nom"]
    print("#" + str(pret["id"]), pret["code"], nom)
    print("    emprunté par", pret["emprunteur"], "(" + pret["matricule"] + ")",
          "le", pret["date_pret"])
    print("    retour prévu le", pret["date_retour_prevue"])
