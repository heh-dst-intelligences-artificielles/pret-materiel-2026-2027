# Application de prêt de matériel du labo : menu principal.
# Lancement : python main.py

import outils


def afficher_menu():
    print()
    print("===== Prêt de matériel du labo =====")
    print("1. Voir tout le matériel")
    print("2. Chercher du matériel")
    print("3. Voir les prêts en cours")
    print("4. Enregistrer un prêt")
    print("5. Enregistrer un retour")
    print("6. Statistiques")
    print("0. Quitter")


def action_voir_materiel(donnees):
    outils.afficher_materiel(donnees["materiel"])


def action_chercher(donnees):
    mot = input("Mot à chercher dans le nom : ")
    resultats = outils.chercher_materiel(donnees["materiel"], mot)
    if len(resultats) == 0:
        print("Aucun matériel ne correspond à", mot)
    else:
        outils.afficher_materiel(resultats)


def action_voir_prets(donnees):
    en_cours = outils.prets_en_cours(donnees["prets"])
    if len(en_cours) == 0:
        print("Aucun prêt en cours.")
    for pret in en_cours:
        outils.afficher_pret(pret, donnees["materiel"])


def action_nouveau_pret(donnees):
    code = input("Code du matériel (par exemple ARD-003) : ").strip().upper()
    matricule = input("Matricule de l'étudiant (par exemple X26-0101) : ").strip()
    emprunteur = input("Prénom et nom : ").strip()
    pret = outils.creer_pret(donnees, code, matricule, emprunteur, outils.date_du_jour())
    if pret is not None:
        outils.sauvegarder_prets(donnees)
        print("Prêt n°", pret["id"], "enregistré, retour prévu le", pret["date_retour_prevue"])


def action_retour(donnees):
    texte = input("Numéro du prêt : ").strip()
    if not texte.isdigit():
        print("Il faut un numéro.")
        return
    reponse = input("Le matériel est-il cassé ? (o/n) : ").strip().lower()
    casse = reponse == "o"
    if outils.rendre_materiel(donnees, int(texte), outils.date_du_jour(), casse):
        outils.sauvegarder_prets(donnees)
        print("Retour enregistré.")
        if casse:
            print("Pensez à remplir la fiche de casse (voir docs/procedure-casse.md).")
    else:
        print("Aucun prêt en cours avec ce numéro.")


def action_statistiques(donnees):
    outils.statistiques(donnees)


def main():
    donnees = outils.charger_prets()
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            action_voir_materiel(donnees)
        elif choix == "2":
            action_chercher(donnees)
        elif choix == "3":
            action_voir_prets(donnees)
        elif choix == "4":
            action_nouveau_pret(donnees)
        elif choix == "5":
            action_retour(donnees)
        elif choix == "6":
            action_statistiques(donnees)
        elif choix == "0":
            print("Au revoir.")
            break
        else:
            print("Choix inconnu.")


if __name__ == "__main__":
    main()
