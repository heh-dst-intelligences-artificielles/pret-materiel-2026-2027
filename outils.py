"""Interface historique des fonctions de l'application.

Les fonctions sont regroupées dans des modules par responsabilité. Les imports
ci-dessous conservent l'interface utilisée par le menu et les tests existants.
"""

from affichage import afficher_materiel, afficher_pret
from dates import (
    DUREES,
    JOURS_DE_FERMETURE,
    calculer_date_retour,
    calculer_retard,
    date_du_jour,
    date_vers_texte,
    est_jour_ouvrable,
    texte_vers_date,
)
from donnees import FICHIER_DONNEES, charger_prets, sauvegarder_prets
from materiel import chercher_materiel, materiel_libre, trouver_materiel
from prets import (
    creer_pret,
    matricule_valide,
    nouvel_id,
    prets_d_un_etudiant,
    prets_en_cours,
    prets_en_retard,
    rendre_materiel,
)
from statistiques import statistiques
