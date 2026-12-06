"""Tests de la génération du tableau de bord HTML."""

from pilotstore.rapport import TITRE, ecrire_rapport, format_euros, generer_html
from tests.test_indicateurs import VENTES


def test_format_euros():
    assert format_euros(12345.6) == "12 345,60 €"


def test_le_rapport_contient_le_titre_et_les_magasins():
    html = generer_html(VENTES)
    assert TITRE in html
    assert "Lyon" in html and "Paris" in html


def test_ecrire_rapport_cree_le_fichier_html(tmp_path):
    fichier = ecrire_rapport(tmp_path)
    assert fichier.name == "index.html"
    assert fichier.read_text(encoding="utf-8").startswith("<!DOCTYPE html>")
