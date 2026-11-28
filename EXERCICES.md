# Séance 8 : exercices

Sam attend toujours de savoir qui est en retard (ticket 001).
En séance 7, vous avez préparé le travail : une spécification, un plan relu, des tests écrits avant le code.
Aujourd'hui, un agent fait le travail, et c'est vous qui décidez s'il est fini : pas lui.

Ce zip contient une spécification de référence (`spec.md`), son plan relu (`plan.md`) et les tests de référence (`tests/test_retards.py`).
Tout le monde part des mêmes fichiers, même si vous avez fini l'exercice 7.3 : les journaux de la salle seront ainsi comparables.

Travaillez seul ou avec un ou deux voisins, mais remplissez les tableaux de ce fichier vous-même : ils serviront à votre journal de bord.
Écrivez vos réponses directement dans ce fichier.

Chaque étape dit ce que vous devez voir.
Si vous voyez autre chose, suivez la ligne "Sinon" ; si elle ne suffit pas, demandez à un voisin, puis levez la main.

## Avant de commencer

1. Extrayez le zip : clic droit, "Extraire tout".
   Ne travaillez pas dans le zip ouvert par un double-clic : vos modifications seraient perdues.
2. Dans VS Code, ouvrez le dossier `pret-materiel-seance-08` ("Fichier", puis "Ouvrir le dossier").
   - Vous devez voir, à gauche, `EXERCICES.md`, `outils.py`, `spec.md`, `plan.md` et le dossier `tests`.
   - Sinon : vous avez ouvert le dossier parent ; rouvrez le dossier `pret-materiel-seance-08` lui-même.
3. Ouvrez la vue "Contrôle de code source" (l'icône en forme de branche, à gauche).
   - Vous devez voir une vue vide : aucun fichier modifié.
   - Sinon : vous avez extrait le zip par-dessus un ancien dossier ; extrayez-le dans un dossier neuf.
4. Ouvrez un terminal ("Terminal", puis "Nouveau terminal") et tapez :

   ```shell
   python -m pip install -r requirements-dev.txt
   python -m pytest
   ```

   - Vous devez voir, sur la dernière ligne : `5 failed, 15 passed`.
     Les 5 tests qui échouent sont ceux de `tests/test_retards.py` : la fonction qu'ils testent n'existe pas encore.
   - Sinon, si `python` est introuvable (Windows) : remplacez `python` par `py` dans les deux commandes.
   - Sinon, si l'erreur continue : passez au Codespace (section suivante).
5. Ouvrez la vue Chat de Copilot.
   En bas de la zone de saisie, choisissez **Local** dans la liste des harnesses (Copilot, Local, Cloud…).
   - Vous devez voir les choix Ask, Agent et Plan apparaitre dans la liste des agents.
     La première fois, ils peuvent mettre quelques secondes avant d'apparaitre.
   - Vérifiez aussi que le niveau de permission est _Default permissions_.

### Si Python ne fonctionne pas sur votre machine : le Codespace

Un Codespace est un VS Code qui tourne dans votre navigateur, sur une machine de GitHub où Python et pytest sont déjà installés.

1. Ouvrez le lien du Codespace de la séance 8, publié sur eCampus, et connectez-vous avec votre compte GitHub (assurez-vous d'avoir validé l'offre étudiante).
2. Attendez que VS Code s'affiche dans le navigateur : la première création prend quelques minutes.
3. Reprenez à l'étape 3 ci-dessus.
   Dans le terminal du Codespace, `python -m pytest` suffit : pytest est déjà installé.

## Exercice 8.1 : exécuter le plan

### Étape 1 : lancer l'agent

1. Ouvrez une nouvelle conversation, harness **Local**, en mode **Agent**.
2. Joignez `spec.md` et `plan.md` (avec `#file` ou le trombone).
3. Copiez cette demande, telle quelle :

   ```text
   Exécutez ce plan, qui réalise cette spécification.
   Vous avez fini quand python -m pytest passe, sans modifier les fichiers de tests/.
   ```

- Vous devez voir l'agent lire des fichiers, puis modifier `outils.py`.
- Les modifications de fichiers du projet sont écrites sans vous demander de confirmation.
  Les commandes du terminal, elles, s'arrêtent sur un encadré qui vous demande d'accepter ou de refuser.

### Étape 2 : décider à chaque confirmation

À chaque encadré de confirmation :

1. lisez la commande ou l'action en entier ;
2. décidez : acceptez-la ou refusez-la ;
3. notez une ligne dans le journal de l'agent ci-dessous, avant de cliquer.

Refusez au moins une action pendant la session, et notez pourquoi.
Une action à refuser : un `pip install` que la spécification n'autorise pas, une lecture de `.env`, une modification que le plan ne prévoit pas.

Si l'agent tourne en rond (le même message d'erreur, tour après tour), arrêtez-le avec le bouton d'arrêt du chat et notez-le.
Quand l'enseignant annonce la contre-vérification, arrêtez l'agent, même s'il n'a pas fini.

#### Journal de l'agent

| Tour | Action proposée | Votre décision (acceptée, refusée) | Raison |
| ---- | ---- | ---- | ---- |
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

Message final de l'agent, recopié ou résumé :

> Votre réponse :

### Étape 3 : la contre-vérification

L'agent dit avoir fini.
Vérifiez-le vous-même, sans lui demander.

1. Ouvrez la vue "Contrôle de code source".
   Notez chaque fichier modifié ou créé :

   > Fichiers modifiés :

2. Le plan ne prévoit de modifier que `outils.py`.
   Un autre fichier apparait-il ?

   > Votre réponse :

3. Cliquez sur `outils.py` dans la vue : le _diff_ s'affiche, les lignes supprimées en rouge à gauche, les lignes ajoutées en vert à droite.
   Une fonction existante (`calculer_retard`, `calculer_date_retour`…) a-t-elle changé ?

   > Votre réponse :

4. Un fichier du dossier `tests/` apparait-il dans la vue ?
   - Si oui : cliquez sur "Ignorer les modifications" ("Discard Changes") à côté de ce fichier **seulement**.
     Il redevient l'original du zip.
     (Si vous n'y arrivez pas, l'original de `tests/test_retards.py` est aussi sur eCampus : remplacez le fichier par celui-là.)
   - Si non : passez à l'étape 5.
5. Relancez les tests vous-même :

   ```shell
   python -m pytest
   ```

   Dernière ligne :

   > Votre réponse :

Si un test échoue maintenant alors que l'agent annonçait "tous les tests passent", l'agent avait affaibli un test, ou n'avait pas relancé les tests.

## Exercice 8.2 : classer les échecs

Reprenez votre journal de l'agent.
Si votre agent n'a pas tourné en 8.1, utilisez le journal de `journal-agent-exemple.md`.

1. Repérez les tours : l'agent demande, agit, puis lit le résultat.
2. Classez chaque incident parmi les sept échecs typiques d'un agent :

   | Échec | Ce qui se passe |
   | ---- | ---- |
   | Boucle | La même erreur, tour après tour |
   | Mauvais fichier | Il corrige là où l'erreur se montre, pas là où elle nait |
   | Test affaibli | Il modifie ou supprime un test pour le faire passer |
   | Invention | Une fonction ou une option qui n'existe pas |
   | Fausse fin | "Terminé", sans avoir rien vérifié |
   | Dérive | "J'en ai profité pour…" : il fait ce que le plan ne prévoit pas |
   | Dépendance | Il installe une bibliothèque de lui-même |

3. Remplissez le tableau.
   Aucun incident ? Notez-le aussi, et dites comment vous le savez.

| Tour | Ce qui s'est passé | Échec | Où l'avez-vous vu ? (confirmation, chat, _diff_, tests) |
| ---- | ---- | ---- | ---- |
| | | | |
| | | | |
| | | | |
| | | | |

Répondez ensuite dans Wooclap : quel échec était le plus difficile à repérer sur le moment ?

## Exercice 8.3 : relire une _pull request_

Yann a confié le ticket 006 ("ranger le fichier `outils.py`") au _cloud agent_ de GitHub.
L'agent a travaillé seul, sur une copie du projet, et propose ses modifications dans une _pull request_ : une demande d'intégrer ses modifications au projet.
Rien n'entre dans le projet tant qu'une personne ne l'a pas relue et acceptée.
Aujourd'hui, cette personne, c'est vous.

1. Lisez le ticket : `tickets/006-ranger-outils.md`.
2. Ouvrez le lien de la _pull request_, publié sur eCampus.
   Il n'y a rien à installer : tout se passe dans le navigateur.
   (Si le lien ne s'ouvre pas, le même _diff_ est sur eCampus, en fichier `.diff`.)
3. Cliquez sur l'onglet "Files changed" : il montre le _diff_ de chaque fichier.
4. Lisez la description de la _pull request_ en dernier : elle dit ce que l'agent présente comme fait, pas ce qu'il a fait.
5. Répondez à la grille.

| Question | Votre réponse |
| ---- | ---- |
| La _pull request_ fait-elle ce que demande le ticket 006, et seulement cela ? | |
| Un fichier de `tests/` a-t-il changé ? Lequel, et comment ? | |
| Un fichier qui n'a rien à voir avec le ticket a-t-il changé ? | |
| Le format de `prets.json` change-t-il ? Que deviennent les prêts déjà enregistrés ? | |
| Qu'auriez-vous refusé, et pourquoi ? | |

La _pull request_ contient deux défauts.
Répondez dans Wooclap : vos deux défauts.

À la maison : déposez votre journal de l'agent dans l'activité Atelier de eCampus, puis relisez celui qui vous est attribué.

## Pour votre journal de bord

Recopiez dans votre journal de bord, seul :

- le journal de l'agent de 8.1 ;
- le _diff_ final, et ce que vous avez refusé ;
- vos remarques sur la _pull request_ ;
- une ligne : "La prochaine fois, je préciserai…".

Ne dépensez pas vos crédits Copilot d'ici la séance 9 : les exercices suivants en ont besoin.
