# Prédire la note moyenne au brevet des collèges à partir de données publiques

Projet de Machine Learning, M2 SIAD, Université de Lille (enseignant : N. Veerapen).
Auteurs : Moussa Menhouk et Dargus Mwete.

## Problématique

Peut-on prédire la note moyenne à l'écrit au diplôme national du brevet (DNB) d'un collège à partir de données publiques (profil social mesuré par l'IPS, secteur, académie, taille) ? Et peut-on faire aussi bien que le résultat « attendu » calculé par le ministère (DEPP) ? La cible principale est la note moyenne à l'écrit de la série générale (régression). Une variante en classification (au-dessus ou en dessous de la médiane nationale) est prévue pour le livrable final.

## État d'avancement

- [x] **Livrable préliminaire** : données et notebook de premières manipulations (`notebooks/01_livrable_preliminaire.ipynb` et son export HTML)
- [ ] Livrable final : modélisation, optimisation et comparaison avec la note attendue de la DEPP

## Sources des données

Les deux jeux sont produits par la DEPP (ministère de l'Éducation nationale) et publiés sur data.gouv.fr :

| Fichier (`data/raw/`) | Jeu de données | Licence affichée |
|---|---|---|
| `fr-en-indicateurs-valeur-ajoutee-colleges.csv` | [Indicateurs de valeur ajoutée des collèges](https://www.data.gouv.fr/datasets/indicateurs-de-valeur-ajoutee-des-colleges) (sessions 2022 à 2025) | Licence Ouverte 2.0 |
| `fr-en-ips-colleges-ap2023.csv` | [Indices de position sociale des collèges (à partir de 2023)](https://www.data.gouv.fr/datasets/ips-colleges-a-partir-de-2023) | non spécifiée sur la fiche |

Le fichier IPS de la rentrée 2022 n'est pas utilisé : son format est différent et le calcul de l'IPS du privé a changé à la rentrée 2023 (voir la partie 1.5 du notebook). Les observations sont les sessions 2024 et 2025.

Les fichiers de `data/raw/` ne sont jamais modifiés. Le jeu joint et nettoyé (`data/processed/colleges_ivac_ips.csv`) est généré par le notebook.

## Installation

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Lancer le notebook

```bash
jupyter notebook notebooks/01_livrable_preliminaire.ipynb
```

Pour l'exécuter de haut en bas sans interface, puis l'exporter en HTML :

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/01_livrable_preliminaire.ipynb
jupyter nbconvert --to html notebooks/01_livrable_preliminaire.ipynb
```

## Structure du projet

```
mon-projet-ml/
├── README.md
├── requirements.txt
├── data/
│   ├── raw/          # les 2 CSV d'origine (non modifiés)
│   └── processed/    # jeu joint IVAC + IPS, généré par le notebook
├── notebooks/
│   ├── 01_livrable_preliminaire.ipynb
│   └── 01_livrable_preliminaire.html
└── src/, tests/, configs/, models/   # squelette de code pour le livrable final (non utilisé ici)
```

## Usage de l'IA générative

Le notebook a été préparé avec l'aide de Claude Code (Anthropic), puis relu et adapté par nous ; c'est indiqué en haut du notebook. Tous les chiffres cités proviennent de cellules exécutées.
