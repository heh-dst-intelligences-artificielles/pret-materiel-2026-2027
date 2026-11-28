"""Vérifie le découpage des responsabilités sans changer l'interface publique."""

import affichage
import dates
import donnees
import materiel
import outils
import prets
import statistiques


def test_outils_reexporte_les_fonctions_des_modules():
    assert outils.charger_prets is donnees.charger_prets
    assert outils.calculer_date_retour is dates.calculer_date_retour
    assert outils.trouver_materiel is materiel.trouver_materiel
    assert outils.creer_pret is prets.creer_pret
    assert outils.afficher_materiel is affichage.afficher_materiel
    assert outils.statistiques is statistiques.statistiques
