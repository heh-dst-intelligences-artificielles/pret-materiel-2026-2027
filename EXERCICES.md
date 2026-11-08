# Séance 6 : exercices

Ce dossier contient l'application de prêt de matériel du labo, qui servira de fil rouge jusqu'à la séance 10.
Aujourd'hui, vous observez ce que Copilot reçoit selon ce que vous lui donnez, puis vous écrivez le fichier d'instructions du projet.

Travaillez seul ou avec un ou deux voisins, mais remplissez les formulaires de ce fichier vous-même : ils serviront à votre journal de bord.
Écrivez vos réponses directement dans ce fichier, sous chaque question.

## Avant de commencer

1. Vérifiez que vous avez extrait le zip ("Extraire tout") et ouvert le dossier `pret-materiel-seance-06` dans VS Code ("Fichier", puis "Ouvrir le dossier").
2. Ouvrez un terminal dans VS Code ("Terminal", puis "Nouveau terminal") et installez pytest avec `python -m pip install -r requirements-dev.txt`.
   Si pytest est déjà installé, pip l'indique et ne change rien.
   Lancez ensuite `python -m pytest`.
   Notez le nombre de tests qui passent : ................
3. Ouvrez la vue "Contrôle de code source" (l'icône en forme de branche, à gauche).
   Elle doit être vide : elle affichera tout ce que vous ou l'agent modifierez aujourd'hui.
4. Dans la vue Chat de Copilot, vérifiez que le niveau de permission est *Manual*.

Pendant toute la séance, lisez chaque commande que l'agent propose avant de l'accepter, et refusez celles que vous ne comprenez pas.

## Exercice 6.1 : même question, trois contextes (10 min)

Une nouvelle stagiaire du labo doit expliquer aux étudiants quand rendre leur matériel.
Elle demande à Copilot comment l'application calcule la date de retour.
La réponse dépend de ce que Copilot a sous les yeux : vous allez le vérifier.

Posez trois fois la question ci-dessous, en mode Ask, chaque fois dans une **nouvelle conversation** (bouton "+" de la vue Chat).

```text
Comment est calculée la date de retour d'un prêt ?
```

1. Version A : sans rien joindre.
2. Version B : en joignant le fichier qui vous semble le bon, avec `#file` ou le trombone.
3. Version C : en ajoutant `#codebase` à la question.

Pour chaque version, notez vos observations.

| Version | La réponse est-elle juste ? | Cite-t-elle un fichier ? Lequel ? | Temps de réponse (environ) |
| ---- | ---- | ---- | ---- |
| A : rien de joint | | | |
| B : fichier joint (lequel : ......) | | | |
| C : `#codebase` | | | |

Une réponse vous parait-elle inventée ? Laquelle, et à quoi le voyez-vous ?

> Votre réponse :

Répondez ensuite dans Wooclap : "Quelle version a donné la meilleure réponse ?"

## Exercice 6.2 : écrire les instructions du projet (25 min)

Sam, responsable du labo, veut voir tout ce qu'un étudiant a emprunté (ticket `tickets/005-historique-d-un-etudiant.md`).
Vous allez confier cette petite fonction à l'agent deux fois : une fois sans instructions de projet, une fois avec les instructions que vous aurez écrites.

### Étape 1 : la demande sans instructions

1. Ouvrez une nouvelle conversation et passez en mode **Agent**.
2. Copiez cette demande, telle quelle :

   ```text
   Lisez le ticket tickets/005-historique-d-un-etudiant.md.
   Ajoutez dans outils.py une fonction prets_d_un_etudiant(liste_prets, matricule)
   qui renvoie la liste de tous les prêts de cet étudiant, y compris ceux qui sont rendus.
   ```

3. Laissez l'agent travailler.
   Lisez chaque commande avant de l'accepter.
4. Quand l'agent s'est arrêté, ne gardez rien de ses modifications pour l'instant : notez d'abord vos observations.

| Question | Votre observation |
| ---- | ---- |
| Quels outils l'agent a-t-il appelés, dans l'ordre ? (liste des actions dans le chat) | |
| Combien de fichiers a-t-il modifiés ? (vue "Contrôle de code source") | |
| A-t-il lancé les tests ? Avec quelle commande ? | |
| Le code ajouté contient-il une classe (`class`) ? | |
| A-t-il ajouté une bibliothèque ou modifié un test existant ? | |

Ensuite :

1. Copiez le code de la fonction produite dans le bloc ci-dessous, pour pouvoir le comparer.

   ```python
   # Collez ici la version 1 de prets_d_un_etudiant
   ```

2. Annulez les modifications de l'agent : dans la vue "Contrôle de code source", cliquez sur la flèche "Ignorer les modifications" ("Discard Changes" si VS Code est en anglais) à côté de chaque fichier modifié, **sauf `EXERCICES.md`**.

### Étape 2 : le fichier d'instructions

Créez le fichier `.github/copilot-instructions.md` (le dossier `.github` est à créer à la racine du projet).
Complétez le modèle ci-dessous en **15 lignes au plus**.
Écrivez seulement ce que l'agent ne peut pas deviner en lisant le code, et donnez la raison de chaque interdit.

```md
# Instructions pour l'agent

## Vérifier
- (Quelle commande lance les tests ? Qu'est-ce qui indique un succès ?)

## Conventions
- (Quelles règles ce projet suit-il, qu'aucun outil ne vérifie ?
  Pensez à ce que vous savez écrire, et savez relire, en première année.)

## Interdits
- (Que l'agent ne doit-il pas faire sans vous demander ? Pourquoi ?
  Relisez vos observations de l'étape 1.)
```

### Étape 3 : la même demande, avec instructions

1. Ouvrez une **nouvelle conversation**, en mode Agent.
2. Copiez exactement la même demande qu'à l'étape 1.
3. Notez vos observations.

| Question | Version 1 (sans instructions) | Version 2 (avec instructions) |
| ---- | ---- | ---- |
| Outils appelés | | |
| Fichiers modifiés | | |
| Tests lancés ? Avec quelle commande ? | | |
| Une classe ? | | |
| Bibliothèque ajoutée ou test modifié ? | | |

Quelle différence vous semble la plus importante ?

> Votre réponse :

Répondez dans Wooclap : "Une différence observée ?"

Gardez les modifications de la version 2 : la séance 7 repartira d'un zip propre, mais votre fichier d'instructions vous servira pour la suite.

## Exercice 6.3 : dans le contexte ou pas ? (5 min, sans ordinateur)

Vous préparez une demande à Copilot pour corriger un test qui échoue dans ce projet.
Pour chaque élément, décidez : **à donner**, **à ne pas donner**, ou **ça dépend**.
Notez votre choix pour chaque élément dans la colonne "Votre choix" ci-dessous, ou dans votre journal de bord.
Puis votez dans Wooclap sur un seul élément, annoncé en classe, et participez à la discussion.

| N° | Élément | Votre choix |
| ---- | ---- | ---- |
| 1 | La trace d'erreur de pytest | |
| 2 | Le fichier `.env` | |
| 3 | Trois prêts fictifs de `prets.json` | |
| 4 | Le registre réel des prêts du labo | |
| 5 | Toute la documentation de pytest | |
| 6 | Le dossier `.venv` | |
| 7 | L'énoncé de l'exercice | |
| 8 | Le fichier de la fonction en cause | |
| 9 | Tous les fichiers du projet, au cas où | |
| 10 | Votre mot de passe HEH | |
| 11 | Une capture d'écran du terminal | |
| 12 | Une conversation sur un autre sujet | |

## Pour votre journal de bord

Recopiez dans votre journal de bord, seul :

- votre fichier d'instructions final ;
- la différence la plus importante observée entre les versions 1 et 2 ;
- la liste des outils appelés par l'agent pendant l'exercice 6.2.

Ne dépensez pas vos crédits Copilot d'ici la séance 7 : les exercices suivants en ont besoin.
