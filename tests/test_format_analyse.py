"""Tests du format d'analyse livré avec le moteur (`SCHEMA.md`) : lignes de séparation."""

import json
import re
from pathlib import Path
from typing import Any

import pas_a_pas.moteur
from pas_a_pas.analyse import lire_analyse

SCHEMA = Path(pas_a_pas.moteur.__file__).parent / "SCHEMA.md"


def blocs_json_valides() -> list[Any]:
    """Les blocs ```json du format livré qui sont du JSON complet (les exemples, pas le gabarit)."""
    blocs = []
    for bloc in re.findall(r"```json\n(.*?)```", SCHEMA.read_text(encoding="utf-8"), re.S):
        try:
            blocs.append(json.loads(bloc))
        except json.JSONDecodeError:
            continue
    return blocs


def regle_des_separations() -> str:
    """Le paragraphe des règles du moteur consacré aux lignes de séparation, en minuscules."""
    texte = SCHEMA.read_text(encoding="utf-8")
    debut = texte.index("- **Lignes de séparation**")
    fin = texte.find("\n- **", debut + 1)
    return texte[debut : fin if fin != -1 else len(texte)].lower()


def test_ca16_le_gabarit_declare_le_champ_separations() -> None:
    """CA-16 (REQ-16) : le gabarit d'analyse livré contient le champ des lignes de séparation."""
    gabarit = SCHEMA.read_text(encoding="utf-8").split("```json\n", 1)[1].split("```", 1)[0]
    assert re.search(r'"separations":\s*\[\{"nom":\s*"[^"]*",\s*"points":', gabarit)


def test_ca16_l_exemple_est_une_analyse_que_le_moteur_accepte() -> None:
    """CA-16 (REQ-16, REQ-15) : l'exemple livré se lit tel quel, lignes de 2 points ou plus."""
    exemples = [b for b in blocs_json_valides() if isinstance(b, dict) and "separations" in b]
    assert exemples, "aucun exemple JSON complet du champ separations"
    cadre = {"x0": 0, "y0": 0, "x1": 1200, "y1": 573, "largeur_cm": 24, "hauteur_cm": 11.46}
    analyse = lire_analyse({**exemples[0], "cadre": cadre})
    assert analyse.separations
    assert all(len(s.points) >= 2 for s in analyse.separations)


def test_ca16_la_regle_decrit_la_ligne_et_ses_pixels() -> None:
    """CA-16 (REQ-16) et technical.md §4.1 : polyligne ouverte d'au moins deux points, en pixels
    de la case, tracée sur 1 px, l'encre sous la ligne allant au morceau voisin."""
    regle = regle_des_separations()
    for attendu in ("polyligne ouverte", "au moins deux points", "pixels de", "1 px", "morceau"):
        assert attendu in regle, attendu


def test_la_regle_signale_que_les_polygones_a_omettre_retirent_de_l_encre() -> None:
    """technical.md §4.1 : l'ancienne façon (petits polygones dans `a_omettre`) retire de l'encre du
    personnage ; la règle le dit pour que l'IA ne l'utilise plus pour séparer."""
    regle = regle_des_separations()
    assert "a_omettre" in regle
    assert "retire" in regle
