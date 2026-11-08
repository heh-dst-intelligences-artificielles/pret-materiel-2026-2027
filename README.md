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
- `outils.py` : tout le reste.
- `tests/` : les tests.
- `pyproject.toml` et `uv.lock` : les dépendances pour uv ; `requirements-dev.txt` : les mêmes pour pip.
- `tickets/` : les demandes du responsable du labo et des utilisateurs.
- `docs/` : le règlement de prêt, la FAQ et la procédure de casse.
- `.env` : la configuration de l'envoi des emails, pas encore utilisée.
