# Mon projet ML

Courte description de l'objectif du projet.

## Structure

```
├── data/          # raw/ et processed/ (non versionnés)
├── notebooks/     # exploration
├── src/           # code source (data, features, models, utils)
├── models/        # modèles entraînés (non versionnés)
├── tests/         # tests unitaires
└── configs/       # hyperparamètres
```

## Installation

```bash
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

## Utilisation

1. Placer le jeu de données dans `data/raw/dataset.csv`
2. Adapter `configs/config.yaml` (colonne cible, hyperparamètres)
3. Entraîner :

```bash
python -m src.models.train
```

## Tests

```bash
pytest
```

## Données

Source du jeu de données : _à compléter_

## Résultats

_à compléter_
