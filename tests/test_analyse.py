"""Tests de pas_a_pas.analyse : une analyse, son cadre, son échelle, ses lignes de séparation."""

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

import pas_a_pas.analyse
import pas_a_pas.moteur
from pas_a_pas.analyse import AnalyseInvalide, Cadre, Separation, echelle, lire_analyse


def cadre_json(**valeurs: Any) -> dict[str, Any]:
    cadre: dict[str, Any] = {
        "x0": 0,
        "y0": 0,
        "x1": 200,
        "y1": 100,
        "largeur_cm": 10,
        "hauteur_cm": 5,
        "feuille": "A4 paysage",
    }
    cadre.update(valeurs)
    return cadre


def test_echelle_moyenne_des_deux_axes() -> None:
    """Échelle : pixels de la case par cm de feuille, moyenne des deux côtés du cadre.

    200 px pour 10 cm donnent 20 px/cm, 100 px pour 4 cm en donnent 25 : l'échelle vaut 22,5.
    """
    cadre = Cadre(x0=0, y0=0, x1=200, y1=100, largeur_cm=10, hauteur_cm=4)
    assert echelle(cadre) == 22.5


def test_lit_le_cadre() -> None:
    """Le cadre de l'analyse est lu avec ses coordonnées en pixels et sa taille en cm."""
    analyse = lire_analyse({"cadre": cadre_json(x0=12, y0=8, x1=212, y1=108)})
    assert analyse.cadre == Cadre(x0=12, y0=8, x1=212, y1=108, largeur_cm=10, hauteur_cm=5)


def test_separations_absentes() -> None:
    """Un champ `separations` absent veut dire aucune ligne de séparation (technical.md §4.1)."""
    assert lire_analyse({"cadre": cadre_json()}).separations == ()


def test_lit_les_separations() -> None:
    """Chaque ligne de séparation est lue, nom et points, dans l'ordre (technical.md §4.1)."""
    analyse = lire_analyse(
        {
            "cadre": cadre_json(),
            "separations": [
                {"nom": "nuque", "points": [[100, 20], [100, 80]]},
                {"nom": "epaule", "points": [[10, 5], [20, 15], [30, 5]]},
            ],
        }
    )
    assert analyse.separations == (
        Separation(nom="nuque", points=((100, 20), (100, 80))),
        Separation(nom="epaule", points=((10, 5), (20, 15), (30, 5))),
    )


@pytest.mark.parametrize("points", [[[100, 20]], []], ids=["un point", "aucun point"])
def test_separation_de_moins_de_deux_points_refusee(points: list[list[int]]) -> None:
    """REQ-15, CA-15 : une ligne de séparation de moins de deux points est refusée, nommée."""
    with pytest.raises(AnalyseInvalide, match="nuque"):
        lire_analyse(
            {
                "cadre": cadre_json(),
                "separations": [
                    {"nom": "epaule", "points": [[10, 5], [30, 5]]},
                    {"nom": "nuque", "points": points},
                ],
            }
        )


def test_moteur_refuse_une_separation_d_un_point(tmp_path: Path) -> None:
    """REQ-15, CA-15 : le moteur refuse l'analyse dont la ligne `nuque` n'a qu'un point.

    Lancé comme dans un dossier d'analyse : message sur la sortie d'erreur, code non nul, rien
    sur la sortie standard (technical.md §4.5).
    """
    outils = tmp_path / "outils"
    outils.mkdir()
    for source in Path(pas_a_pas.moteur.__file__).parent.glob("*.py"):
        if source.name != "__init__.py":
            shutil.copy(source, outils / source.name)
    for police in Path(pas_a_pas.moteur.__file__).parent.glob("DejaVuSans-Bold.*"):
        shutil.copy(police, outils / police.name)
    shutil.copy(pas_a_pas.analyse.__file__, outils / "analyse.py")
    case = np.full((100, 200), 255, np.uint8)
    Image.fromarray(case).save(tmp_path / "case.jpg", format="PNG")
    analyse = {
        "personnage": {"nom": "Test", "polygones": [[[0, 0], [199, 0], [199, 99], [0, 99]]]},
        "cadre": cadre_json(),
        "parties": [{"id": "tout", "polygones": [[[0, 0], [199, 0], [199, 99], [0, 99]]]}],
        "separations": [{"nom": "nuque", "points": [[100, 20]]}],
    }
    (tmp_path / "analyse.json").write_text(json.dumps(analyse), encoding="utf8")
    subprocess.run([sys.executable, "outils/couches.py"], cwd=tmp_path, check=True)

    resultat = subprocess.run(
        [sys.executable, "outils/verifier.py"], cwd=tmp_path, capture_output=True, text=True
    )

    assert resultat.returncode != 0
    assert "nuque" in resultat.stderr
    assert "Traceback" not in resultat.stderr
    assert resultat.stdout == ""
