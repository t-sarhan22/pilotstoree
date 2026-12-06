"""Génération du tableau de bord PilotStore au format HTML.

Lancement depuis la racine du projet :  python -m pilotstore.rapport
Le fichier produit est public/index.html.
"""

from pathlib import Path

from pilotstore.donnees import RACINE, charger_ventes
from pilotstore.indicateurs import (
    ca_par_magasin,
    chiffre_affaires,
    meilleur_magasin,
    nombre_commandes,
    panier_moyen,
)

TITRE = "Tableau de bord PilotStore — Ventes T1 2026 (validé)"
DOSSIER_SORTIE = RACINE / "public"


def format_euros(montant: float) -> str:
    """Affiche un montant au format français : 12 345,60 €."""
    return f"{montant:,.2f} €".replace(",", " ").replace(".", ",")


def generer_html(ventes: list[dict]) -> str:
    """Construit la page HTML du tableau de bord à partir des ventes."""
    par_magasin = ca_par_magasin(ventes)
    maximum = max(par_magasin.values())
    barres = "\n".join(
        f'<tr><td>{magasin}</td><td class="barre"><div style="width:{montant / maximum * 100:.0f}%">'
        f"</div></td><td>{format_euros(montant)}</td></tr>"
        for magasin, montant in par_magasin.items()
    )
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{TITRE}</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 40px; color: #373545; }}
  h1 {{ color: #3494BA; }}
  .kpis {{ display: flex; gap: 20px; margin: 30px 0; }}
  .kpi {{ background: #ECF5F8; border-radius: 10px; padding: 20px; min-width: 180px; }}
  .kpi b {{ display: block; font-size: 26px; color: #3494BA; }}
  table {{ border-collapse: collapse; width: 100%; max-width: 800px; }}
  td {{ padding: 8px; border-bottom: 1px solid #ddd; }}
  .barre {{ width: 50%; }}
  .barre div {{ background: #3494BA; height: 18px; border-radius: 4px; }}
</style>
</head>
<body>
<h1>{TITRE}</h1>
<div class="kpis">
  <div class="kpi"><b>{format_euros(chiffre_affaires(ventes))}</b>Chiffre d'affaires</div>
  <div class="kpi"><b>{nombre_commandes(ventes)}</b>Commandes</div>
  <div class="kpi"><b>{format_euros(panier_moyen(ventes))}</b>Panier moyen</div>
  <div class="kpi"><b>{meilleur_magasin(ventes)}</b>Meilleur magasin</div>
</div>
<h2>Chiffre d'affaires par magasin</h2>
<table>
{barres}
</table>
</body>
</html>
"""


def ecrire_rapport(dossier: Path = DOSSIER_SORTIE) -> Path:
    """Écrit le tableau de bord dans dossier/index.html et renvoie son chemin."""
    dossier.mkdir(parents=True, exist_ok=True)
    fichier = dossier / "index.html"
    fichier.write_text(generer_html(charger_ventes()), encoding="utf-8")
    return fichier


if __name__ == "__main__":
    print(f"Rapport généré : {ecrire_rapport()}")
