"""Calcul des indicateurs de vente affichés dans le tableau de bord."""


def montant_ligne(ligne: dict) -> float:
    """Montant d'une ligne de vente : quantité x prix unitaire."""
    return ligne["quantite"] * ligne["prix_unitaire"]


def chiffre_affaires(ventes: list[dict]) -> float:
    """Chiffre d'affaires total, arrondi au centime."""
    return round(sum(montant_ligne(ligne) for ligne in ventes), 2)


def nombre_commandes(ventes: list[dict]) -> int:
    """Nombre de commandes distinctes (une commande peut avoir plusieurs lignes)."""
    return len({ligne["id_commande"] for ligne in ventes})


def panier_moyen(ventes: list[dict]) -> float:
    """Panier moyen : chiffre d'affaires divisé par le nombre de commandes."""
    commandes = nombre_commandes(ventes)
    if commandes == 0:
        return 0.0
    return round(chiffre_affaires(ventes) / commandes, 2)


def ca_par_magasin(ventes: list[dict]) -> dict[str, float]:
    """Chiffre d'affaires par magasin, du plus élevé au plus faible."""
    totaux: dict[str, float] = {}
    for ligne in ventes:
        magasin = ligne["magasin"]
        totaux[magasin] = totaux.get(magasin, 0.0) + montant_ligne(ligne)
    tries = sorted(totaux.items(), key=lambda paire: paire[1], reverse=True)
    return {magasin: round(montant, 2) for magasin, montant in tries}


def meilleur_magasin(ventes: list[dict]) -> str:
    """Magasin qui réalise le plus gros chiffre d'affaires."""
    return next(iter(ca_par_magasin(ventes)))
