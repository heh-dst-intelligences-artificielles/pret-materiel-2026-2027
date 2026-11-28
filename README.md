# Prêt de matériel du labo

Petite application en ligne de commande qui enregistre qui emprunte quel matériel du labo (Arduino, capteurs, câbles, outils) et jusqu'à quand.

## Lancer l'application

```bash
python main.py
```

Les données sont dans `prets.json`.

## Lancer les tests

Avec uv, qui installe pytest au premier lancement :

```bash
uv run pytest
```

Sans uv, installez pytest une fois avec pip, puis lancez les tests :

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Fichiers

- `main.py` : le menu.
- `donnees.py` : lecture et écriture de `prets.json`.
- `dates.py` : conversions et calculs de dates.
- `materiel.py` : recherche et disponibilité du matériel.
- `prets.py` : création, retour et recherche des prêts.
- `affichage.py` : affichage du matériel et des prêts.
- `statistiques.py` : statistiques de l'application.
- `outils.py` : interface historique regroupant les fonctions des modules.
- `tests/` : les tests.
- `pyproject.toml` et `uv.lock` : les dépendances pour uv ; `requirements-dev.txt` : les mêmes pour pip.
- `tickets/` : les demandes du responsable du labo et des utilisateurs.
- `spec.md` et `plan.md` : la spécification et le plan du ticket 001.
- `EXERCICES.md` et `journal-agent-exemple.md` : les consignes de la séance.
- `docs/` : le règlement de prêt, la FAQ et la procédure de casse.
- `.env` : la configuration de l'envoi des emails, pas encore utilisée.
- `.devcontainer/` : la configuration du Codespace ; inutile sur votre machine.
