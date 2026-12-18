# Prédire la note moyenne au brevet des collèges à partir de données publiques

Projet de Machine Learning, M2 SIAD, Université de Lille (enseignant : N. Veerapen).
Binôme : Moussa Menhouk, [NOM 2].

Dépôt : https://github.com/moussalabs/mon-projet-ml

## Problématique

Peut-on prédire la note moyenne à l'écrit au diplôme national du brevet (DNB) d'un collège à partir de données publiques (profil social mesuré par l'IPS, secteur, académie, taille) ? Et peut-on faire aussi bien que le résultat « attendu » calculé par le ministère (DEPP) ? La cible principale est la note moyenne à l'écrit de la série générale (régression). Une variante en classification (au-dessus ou en dessous de la médiane nationale) est prévue pour le livrable final.

## État d'avancement

- [x] **Livrable préliminaire** : données et notebook de premières manipulations (`notebooks/01_livrable_preliminaire.ipynb` et son export HTML)
- [ ] Livrable final : modélisation, optimisation et comparaison avec la note attendue de la DEPP

## Sources des données

Les trois jeux sont produits par la DEPP (ministère de l'Éducation nationale) et publiés sur data.gouv.fr :

| Fichier (`data/raw/`) | Jeu de données | Licence affichée |
|---|---|---|
| `fr-en-indicateurs-valeur-ajoutee-colleges.csv` | [Indicateurs de valeur ajoutée des collèges](https://www.data.gouv.fr/datasets/indicateurs-de-valeur-ajoutee-des-colleges) (sessions 2022 à 2025) | Licence Ouverte 2.0 |
| `fr-en-ips-colleges-ap2022.csv` | [Indices de position sociale dans les collèges (2022)](https://www.data.gouv.fr/datasets/indices-de-position-sociale-dans-les-colleges-a-partir-de-2022) | Licence Ouverte 2.0 |
| `fr-en-ips-colleges-ap2023.csv` | [Indices de position sociale des collèges (à partir de 2023)](https://www.data.gouv.fr/datasets/ips-colleges-a-partir-de-2023) | non spécifiée sur la fiche |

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

## Structure du dépôt

```
mon-projet-ml/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/          # les 3 CSV d'origine (non modifiés)
│   └── processed/    # jeu joint IVAC + IPS, généré par le notebook
├── notebooks/
│   ├── 01_livrable_preliminaire.ipynb
│   └── 01_livrable_preliminaire.html
├── src/, tests/, configs/, models/   # squelette de code pour le livrable final (non utilisé ici)
└── livrable_preliminaire.zip   # archive déposée sur Moodle (non versionnée)
```

## Usage de l'IA générative

Une IA générative (Claude, Anthropic) a été utilisée pour proposer des jeux de données et des problématiques, pour réaliser une première exploration des données et pour produire le code et la structure du notebook (Claude Code). Toutes ses contributions sont signalées dans le notebook par un encadré 🤖. Tous les chiffres cités ont été recalculés dans des cellules exécutées, puis relus par nous.
