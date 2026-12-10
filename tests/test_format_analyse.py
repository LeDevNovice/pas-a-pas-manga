"""Tests du format d'analyse livré avec le moteur (`SCHEMA.md`) : lignes de séparation."""

import json
import re
from pathlib import Path
from typing import Any

import pas_a_pas.moteur
from pas_a_pas.analyse import TYPES_D_ELEMENT, lire_analyse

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


# --- Format v2 : les éléments de la case (M4.7) -------------------------------------------------

CONSIGNE = SCHEMA.parent / "CONSIGNE.md"
CADRE_DE_TEST = {"x0": 0, "y0": 0, "x1": 1200, "y1": 573, "largeur_cm": 24, "hauteur_cm": 11.46}


def regle_des_elements() -> str:
    """Le paragraphe des règles du moteur consacré aux éléments de la case, en minuscules."""
    texte = SCHEMA.read_text(encoding="utf-8")
    debut = texte.index("- **Éléments de la case**")
    fin = texte.find("\n- **", debut + 1)
    return texte[debut : fin if fin != -1 else len(texte)].lower()


def test_req16_le_gabarit_declare_le_champ_elements() -> None:
    """REQ-16 (format v2) : le gabarit livré contient `elements`, avec ses champs obligatoires."""
    gabarit = SCHEMA.read_text(encoding="utf-8").split("```json\n", 1)[1].split("```", 1)[0]
    assert re.search(
        r'"elements":\s*\[\s*\{"id":\s*"[^"]*",\s*"type":\s*"[^"]*",\s*"titre":\s*"[^"]*",'
        r'\s*"polygones":',
        gabarit,
    )


def test_req16_la_regle_donne_exactement_les_sept_types_du_moteur() -> None:
    """REQ-16, technical.md §4.7 : la règle nomme les sept types du moteur, et eux seuls."""
    regle = regle_des_elements()
    types_ecrits = re.search(r"`type`[^\n]*?parmi ((?:`[a-z]+`(?:, | et |\s)*)+)", regle)
    assert types_ecrits, "la règle ne donne pas la liste des types"
    assert tuple(re.findall(r"`([a-z]+)`", types_ecrits[1])) == TYPES_D_ELEMENT


def test_req62_l_exemple_d_elements_est_une_analyse_que_le_moteur_accepte() -> None:
    """REQ-16, REQ-62, REQ-63 : l'exemple livré se lit tel quel, chaque élément dans la séquence."""
    exemples = [b for b in blocs_json_valides() if isinstance(b, dict) and "elements" in b]
    assert exemples, "aucun exemple JSON complet du champ elements"
    analyse = lire_analyse({**exemples[0], "cadre": CADRE_DE_TEST})
    assert len(analyse.elements) >= 2
    assert all(e.id in analyse.sequence_croquis for e in analyse.elements)


def test_req63_la_regle_dit_que_l_element_absent_de_la_sequence_est_refuse() -> None:
    """REQ-63 : la séquence fixe l'ordre des étapes des éléments ; un élément qui y manque fait
    refuser l'analyse."""
    regle = regle_des_elements()
    assert "sequence_croquis" in regle
    assert "manque" in regle and "refuser l'analyse" in regle


def test_la_regle_donne_le_premier_element_qui_contient_le_pixel() -> None:
    """technical.md §4.7, chevauchement : le personnage principal d'abord, puis le premier élément
    de la liste qui contient le pixel ; un texte se déclare donc avant sa bulle."""
    regle = regle_des_elements()
    assert "personnage principal" in regle
    assert "premier élément" in regle
    assert "avant sa bulle" in regle


def test_req64_la_regle_demande_des_zones_grossieres_et_refuse_les_masques() -> None:
    """REQ-64, technical.md §4.7 : zones grossières ; un champ hors du format ou une chaîne `data:`
    fait refuser l'analyse."""
    regle = regle_des_elements()
    assert "grossièr" in regle
    assert "masque" in regle
    assert "`data:`" in regle
    assert "champ" in regle and "hors du format" in regle


def test_la_consigne_demande_de_declarer_tous_les_elements_et_de_pretraiter() -> None:
    """M4.7 : la consigne livrée avec le moteur demande de lancer le prétraitement (REQ-65) et de
    déclarer tous les éléments de la case (REQ-60, REQ-62), en zones grossières (REQ-64)."""
    consigne = CONSIGNE.read_text(encoding="utf-8")
    assert "python3 outils/pretraiter.py" in consigne
    assert "pretraitement.json" in consigne and "masque_texte.png" in consigne
    bas = consigne.lower()
    assert "tous les éléments" in bas
    assert "sequence_croquis" in bas
    assert "grossièr" in bas
    assert "schema.md" in bas


def test_la_consigne_donne_un_ordre_conseille_des_elements() -> None:
    """technical.md §4.7 : la consigne donne un ordre conseillé ; le moteur n'impose aucun ordre par
    type, une bulle qui cache un visage se place avant lui."""
    bas = CONSIGNE.read_text(encoding="utf-8").lower()
    debut = bas.index("ordre conseillé")
    ordre = bas[debut : bas.index("\n4.", debut)]
    assert "personnage principal" in ordre
    assert "chaque bulle suivie de son texte" in ordre
    assert "une bulle qui cache un visage se dessine avant lui" in ordre
    assert ordre.index("décor") < ordre.index("trames")
