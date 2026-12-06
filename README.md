# PilotStore — tableau de bord des ventes

Calcule les indicateurs de vente des magasins PilotStore (chiffre d'affaires,
nombre de commandes, panier moyen, chiffre d'affaires par magasin) et les
publie dans une page HTML.
## Structure

```
projet_pilotstore/
├── data/ventes.csv        ventes des magasins (données fictives)
├── pilotstore/            le code Python
│   ├── donnees.py         lecture du fichier de ventes
│   ├── indicateurs.py     calcul des indicateurs
│   └── rapport.py         génération du tableau de bord HTML
├── tests/                 tests automatisés (pytest)
├── tp/                    fichiers de pipeline utilisés pendant le TP
├── requirements.txt       outils : pytest, ruff
└── pyproject.toml         configuration de pytest et ruff
```
Lancer le tableau de bord : python -m pilotstore.rapport