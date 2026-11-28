# Tests des fonctions de outils.py.
# Lancement, depuis le dossier du projet : python -m pytest

from datetime import date

import outils


def donnees_exemple():
    """Renvoie un petit jeu de données, nouveau à chaque appel."""
    return {
        "materiel": [
            {"code": "ARD-001", "nom": "Arduino Uno R3", "categorie": "arduino", "etat": "ok"},
            {"code": "CAB-001", "nom": "Câble USB-B 1 m", "categorie": "cable", "etat": "ok"},
            {"code": "OUT-001", "nom": "Fer à souder", "categorie": "outil", "etat": "casse"},
        ],
        "prets": [
            {
                "id": 1,
                "code": "CAB-001",
                "matricule": "X26-0101",
                "emprunteur": "Ada Exemple",
                "date_pret": "2026-11-02",
                "date_retour_prevue": "2026-11-09",
                "rendu": False,
                "date_rendu": None,
            },
        ],
    }


def test_texte_vers_date():
    assert outils.texte_vers_date("2026-11-03") == date(2026, 11, 3)


def test_date_vers_texte():
    assert outils.date_vers_texte(date(2026, 1, 5)) == "2026-01-05"


def test_date_retour_arduino():
    # mardi 3 novembre + 14 jours = mardi 17 novembre
    assert outils.calculer_date_retour("arduino", date(2026, 11, 3)) == date(2026, 11, 17)


def test_date_retour_cable():
    assert outils.calculer_date_retour("cable", date(2026, 11, 3)) == date(2026, 11, 10)


def test_date_retour_samedi_reportee_au_lundi():
    # mercredi 4 novembre + 3 jours = samedi 7, reporté au lundi 9
    assert outils.calculer_date_retour("outil", date(2026, 11, 4)) == date(2026, 11, 9)


def test_matricule_valide():
    assert outils.matricule_valide("X26-0101")


def test_matricule_invalide():
    assert not outils.matricule_valide("x26-0101")
    assert not outils.matricule_valide("X26-01")
    assert not outils.matricule_valide("X260-101")


def test_trouver_materiel():
    donnees = donnees_exemple()
    objet = outils.trouver_materiel(donnees["materiel"], "ARD-001")
    assert objet["nom"] == "Arduino Uno R3"
    assert outils.trouver_materiel(donnees["materiel"], "ARD-999") is None


def test_materiel_libre():
    donnees = donnees_exemple()
    assert outils.materiel_libre(donnees, "ARD-001")
    assert not outils.materiel_libre(donnees, "CAB-001")  # déjà prêté
    assert not outils.materiel_libre(donnees, "OUT-001")  # cassé


def test_creer_pret():
    donnees = donnees_exemple()
    pret = outils.creer_pret(donnees, "ARD-001", "X26-0102", "Bob Fictif", date(2026, 11, 3))
    assert pret["id"] == 2
    assert pret["date_retour_prevue"] == "2026-11-17"
    assert len(donnees["prets"]) == 2


def test_creer_pret_materiel_deja_prete():
    donnees = donnees_exemple()
    pret = outils.creer_pret(donnees, "CAB-001", "X26-0102", "Bob Fictif", date(2026, 11, 3))
    assert pret is None
    assert len(donnees["prets"]) == 1


def test_rendre_materiel():
    donnees = donnees_exemple()
    assert outils.rendre_materiel(donnees, 1, date(2026, 11, 5))
    assert donnees["prets"][0]["rendu"]
    assert donnees["prets"][0]["date_rendu"] == "2026-11-05"


def test_prets_d_un_etudiant_garde_les_prets_rendus():
    prets = [
        {"id": 1, "matricule": "X26-0101", "rendu": True},
        {"id": 2, "matricule": "X26-0102", "rendu": False},
        {"id": 3, "matricule": "X26-0101", "rendu": False},
    ]
    resultat = outils.prets_d_un_etudiant(prets, "X26-0101")
    assert [pret["id"] for pret in resultat] == [1, 3]


def test_prets_d_un_etudiant_sans_pret():
    prets = [{"id": 1, "matricule": "X26-0102", "rendu": False}]
    assert outils.prets_d_un_etudiant(prets, "X26-0101") == []


def test_prets_d_un_etudiant_liste_vide():
    assert outils.prets_d_un_etudiant([], "X26-0101") == []
