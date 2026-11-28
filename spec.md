# Spécification : lister les prêts en retard

Ticket : 001, prévenir des retards
Rédigée par : l'enseignant du cours, le 2026-11-23, comme spécification de référence de la séance 8

## Objectif

Sam, le responsable du labo, veut savoir chaque jour qui est en retard.
Aujourd'hui, Nadia relit toute la liste des prêts chaque matin (ticket 001) : la fonction lui fait gagner ce temps.

## Comportement attendu

Une fonction `prets_en_retard(liste_prets, aujourd_hui)`, dans `outils.py`, renvoie la liste des prêts en retard le jour `aujourd_hui`.
`liste_prets` est une liste de prêts au format de `prets.json` ; `aujourd_hui` est un objet `date`.
Les prêts renvoyés sont ceux de `liste_prets`, dans le même ordre.

Un prêt est en retard le jour `aujourd_hui` si les deux conditions suivantes sont remplies :

1. il n'est pas rendu ;
2. au moins un jour ouvrable est passé depuis sa date de retour, `aujourd_hui` compris.

La date de retour est la date prévue du prêt ; si le labo est fermé ce jour-là, c'est le premier jour ouvrable qui suit (article 4 du règlement).

## Contraintes

- Un jour ouvrable est un jour où le labo est ouvert : ni samedi, ni dimanche, ni jour de fermeture (article 3 du règlement).
- Le retard se compte en jours ouvrables (article 8 du règlement).
- Les jours de fermeture de 2026-2027 sont ceux du tableau de `docs/horaires-et-fermetures.md`, recopiés dans `outils.py`.
- Python et pytest seulement, aucune nouvelle bibliothèque (`.github/copilot-instructions.md`).
- Les fonctions existantes de `outils.py` ne changent pas.

## Hors périmètre

- Aucun mail aux étudiants : le secrétariat l'interdit sans son accord (ticket 002).
- Aucune liste nominative affichée sur la porte, même si le ticket 002 le propose : l'article 10 du règlement l'interdit.
- Pas d'option dans le menu : elle fera l'objet d'une tâche suivante, une fois la fonction relue (décision de Sam, le 2026-11-23).
- Pas de correction de `calculer_retard` ni de `calculer_date_retour`, même si elles ne respectent pas le règlement : un autre ticket s'en chargera.

## Critères d'acceptation

Chaque critère est vérifié par un test de `tests/test_retards.py`.

1. Retour prévu le mardi 17 novembre 2026 et non rendu : le prêt est en retard le jeudi 19 ; un prêt dont le retour est prévu le 25 ne l'est pas.
2. Retour prévu le jeudi 19 novembre : le prêt n'est pas en retard le jeudi 19.
3. Un prêt rendu n'est jamais en retard, même rendu après la date prévue.
4. Retour prévu le vendredi 27 novembre : le prêt n'est pas en retard le samedi 28 ni le dimanche 29 ; il l'est le lundi 30.
5. Retour prévu le mercredi 11 novembre, jour férié : le retour est reporté au jeudi 12 ; le prêt n'est pas en retard le 12, il l'est le vendredi 13.
