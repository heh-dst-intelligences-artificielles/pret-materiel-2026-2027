# Plan : lister les prêts en retard (ticket 001)

Plan proposé par l'agent Plan à partir de `spec.md`, puis relu et corrigé avec les six questions de la séance 7.
Les corrections apportées à la relecture sont à la fin.

## Étapes

1. Dans `outils.py`, section "Dates", ajouter la constante `JOURS_DE_FERMETURE` : une liste de périodes `(début, fin)`, bornes comprises, au format "AAAA-MM-JJ", recopiée du tableau de `docs/horaires-et-fermetures.md`.
   Finie quand : la liste compte 8 périodes, chacune identique à une ligne du tableau.
2. Dans `outils.py`, ajouter la fonction `est_jour_ouvrable(une_date)`, qui renvoie `False` un samedi, un dimanche ou un jour d'une période de `JOURS_DE_FERMETURE`, et `True` sinon.
   Finie quand : `python -m pytest` donne toujours 15 tests réussis dans `tests/test_outils.py`.
3. Dans `outils.py`, ajouter la fonction `prets_en_retard(liste_prets, aujourd_hui)`.
   Pour chaque prêt non rendu, elle avance la date de retour prévue jusqu'au premier jour ouvrable, puis cherche un jour ouvrable entre le lendemain de cette date et `aujourd_hui` compris ; si elle en trouve un, le prêt est en retard.
   Finie quand : les 5 tests de `tests/test_retards.py` passent.
4. Lancer `python -m pytest` et résumer : fichiers modifiés, fonctions ajoutées.
   Finie quand : la dernière ligne indique 20 tests réussis, sans "failed", et le seul fichier modifié est `outils.py`.

## Corrections apportées à la relecture

- Supprimé : "modifier `calculer_retard` pour compter les jours ouvrables" ; la spécification interdit de changer les fonctions existantes.
- Supprimé : "ajouter l'option 7 au menu de `main.py`" ; c'est hors périmètre.
- Ajouté : la condition de fin de chaque étape ; le plan proposé n'en donnait que pour la dernière.
- Précisé à l'étape 3 : "le lendemain de cette date" ; le plan proposé ne disait pas si le jour de retour lui-même compte.
