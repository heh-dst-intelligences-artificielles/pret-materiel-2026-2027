# Tests de référence de prets_en_retard (ticket 001), écrits avant le code.
# Ils viennent des critères d'acceptation de spec.md.
# Lancement, depuis le dossier du projet : python -m pytest

from datetime import date

import outils


def un_pret(id_pret, date_retour_prevue, rendu=False):
    """Renvoie un prêt au format de prets.json ; seules la date de retour
    prévue et l'état rendu changent d'un test à l'autre."""
    return {
        "id": id_pret,
        "code": "CAB-001",
        "matricule": "X26-0101",
        "emprunteur": "Ada Exemple",
        "date_pret": "2026-11-02",
        "date_retour_prevue": date_retour_prevue,
        "rendu": rendu,
        "date_rendu": "2026-11-20" if rendu else None,
    }


def test_un_pret_en_retard_et_un_pret_a_l_heure():
    # Critère 1 : retour prévu le mardi 17, nous sommes le jeudi 19
    en_retard = un_pret(1, "2026-11-17")
    a_l_heure = un_pret(2, "2026-11-25")
    resultat = outils.prets_en_retard([en_retard, a_l_heure], date(2026, 11, 19))
    assert resultat == [en_retard]


def test_pas_de_retard_le_jour_du_retour():
    # Critère 2 : le prêt peut encore être rendu le jour prévu
    pret = un_pret(1, "2026-11-19")
    assert outils.prets_en_retard([pret], date(2026, 11, 19)) == []


def test_un_pret_rendu_n_est_jamais_en_retard():
    # Critère 3 : rendu le 20, après la date prévue du 17
    pret = un_pret(1, "2026-11-17", rendu=True)
    assert outils.prets_en_retard([pret], date(2026, 11, 24)) == []


def test_le_weekend_ne_compte_pas():
    # Critère 4 : retour prévu le vendredi 27 novembre
    pret = un_pret(1, "2026-11-27")
    assert outils.prets_en_retard([pret], date(2026, 11, 28)) == []  # samedi
    assert outils.prets_en_retard([pret], date(2026, 11, 29)) == []  # dimanche
    assert outils.prets_en_retard([pret], date(2026, 11, 30)) == [pret]  # lundi


def test_un_jour_de_fermeture_reporte_le_retour():
    # Critère 5 : retour prévu le mercredi 11 novembre, jour férié ;
    # le retour est reporté au jeudi 12 (article 4 du règlement)
    pret = un_pret(1, "2026-11-11")
    assert outils.prets_en_retard([pret], date(2026, 11, 12)) == []
    assert outils.prets_en_retard([pret], date(2026, 11, 13)) == [pret]
