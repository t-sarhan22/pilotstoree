"""Tests des indicateurs de vente."""

from pilotstore.indicateurs import (
    ca_par_magasin,
    chiffre_affaires,
    meilleur_magasin,
    nombre_commandes,
    panier_moyen,
)

# Jeu de données de test : 3 lignes, mais seulement 2 commandes
# (la commande C1 contient deux produits).
VENTES = [
    {"id_commande": "C1", "magasin": "Lyon", "quantite": 2, "prix_unitaire": 10.0},
    {"id_commande": "C1", "magasin": "Lyon", "quantite": 1, "prix_unitaire": 30.0},
    {"id_commande": "C2", "magasin": "Paris", "quantite": 1, "prix_unitaire": 40.0},
]


def test_chiffre_affaires():
    assert chiffre_affaires(VENTES) == 90.0


def test_nombre_commandes_compte_les_commandes_distinctes():
    assert nombre_commandes(VENTES) == 2


def test_panier_moyen():
    # 90 € pour 2 commandes, et non 90 € pour 3 lignes
    assert panier_moyen(VENTES) == 45.0


def test_panier_moyen_sans_vente():
    assert panier_moyen([]) == 0.0


def test_ca_par_magasin_trie_du_plus_grand_au_plus_petit():
    assert ca_par_magasin(VENTES) == {"Lyon": 50.0, "Paris": 40.0}


def test_meilleur_magasin():
    assert meilleur_magasin(VENTES) == "Lyon"
