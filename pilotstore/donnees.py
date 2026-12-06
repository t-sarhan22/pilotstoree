"""Lecture des données de ventes PilotStore."""

import csv
from pathlib import Path

# Racine du projet : le dossier qui contient le package pilotstore/
RACINE = Path(__file__).resolve().parent.parent
FICHIER_VENTES = RACINE / "data" / "ventes.csv"


def charger_ventes(chemin: Path = FICHIER_VENTES) -> list[dict]:
    """Lit le fichier CSV des ventes et convertit les colonnes numériques.

    Chaque ligne du fichier correspond à un produit d'une commande :
    une commande peut donc occuper plusieurs lignes.
    """
    with open(chemin, encoding="utf-8", newline="") as fichier:
        lignes = list(csv.DictReader(fichier))
    for ligne in lignes:
        ligne["quantite"] = int(ligne["quantite"])
        ligne["prix_unitaire"] = float(ligne["prix_unitaire"])
    return lignes
