"""Tests de la commande pas-a-pas-stabilite, sur des dossiers d'analyse synthétiques.

Un dossier d'analyse porte `case.jpg` et `analyse.json`, noms que lit le moteur figé.
Échelle commune des cas (product.md, « Stabilité ») : cadre de 1000 × 600 px pour 25 × 15 cm,
soit 40 px/cm ; 0,5 cm = 20 px.
"""

import json
from pathlib import Path
from typing import Any

import pytest

from pas_a_pas.stabilite.script import main

Points = dict[str, tuple[float, float]]
CADRE = (0, 0, 1000, 600)


def dossier(
    parent: Path,
    nom: str,
    reperes: Points,
    cadre: tuple[float, float, float, float] = CADRE,
    largeur_cm: float = 25,
    hauteur_cm: float = 15,
    case: bytes = b"case-1",
) -> Path:
    """Un dossier d'analyse : la case (octets bruts) et son analyse."""
    chemin = parent / nom
    chemin.mkdir()
    (chemin / "case.jpg").write_bytes(case)
    x0, y0, x1, y1 = cadre
    donnees: dict[str, Any] = {
        "cadre": {
            "x0": x0,
            "y0": y0,
            "x1": x1,
            "y1": y1,
            "largeur_cm": largeur_cm,
            "hauteur_cm": hauteur_cm,
        },
        "reperes": [
            {"id": ident, "nom": f"repère {ident}", "x": x, "y": y}
            for ident, (x, y) in reperes.items()
        ],
    }
    (chemin / "analyse.json").write_text(json.dumps(donnees), encoding="utf-8")
    return chemin


def decales(ecarts: list[float]) -> tuple[Points, Points]:
    """Deux jeux de repères dont la i-ème paire est distante de ecarts[i] px, à l'horizontale."""
    premiers = {f"R{i}": (100.0 + 150 * i, 100.0) for i in range(len(ecarts))}
    seconds = {f"S{i}": (100.0 + 150 * i + e, 100.0) for i, e in enumerate(ecarts)}
    return premiers, seconds


def lancer(capsys: pytest.CaptureFixture[str], *dossiers: Path) -> tuple[int, str, str]:
    code = main([str(d) for d in dossiers])
    sortie = capsys.readouterr()
    return code, sortie.out, sortie.err


def test_part_des_paires_proches_et_conclusion_stable(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-42, REQ-43, CA-42 : paires à 5, 10, 19, 15 et 30 px → « 80 % » et « stable »."""
    premiers, seconds = decales([5, 10, 19, 15, 30])
    code, sortie, _ = lancer(
        capsys, dossier(tmp_path, "a", premiers), dossier(tmp_path, "b", seconds)
    )
    assert code == 0
    assert "80 %" in sortie
    assert "stable" in sortie
    assert "instable" not in sortie


def test_vingt_pixels_ne_sont_pas_moins_de_un_demi_centimetre(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-42, REQ-43, CA-42 : paires à 5, 10, 20, 15 et 30 px → « 60 % » et « instable »."""
    premiers, seconds = decales([5, 10, 20, 15, 30])
    code, sortie, _ = lancer(
        capsys, dossier(tmp_path, "a", premiers), dossier(tmp_path, "b", seconds)
    )
    assert code == 0
    assert "60 %" in sortie
    assert "instable" in sortie


@pytest.mark.parametrize("ordre", [1, -1])
def test_distance_de_chaque_paire_en_cm_a_l_echelle_moyenne(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], ordre: int
) -> None:
    """REQ-41, CA-41 : 40 et 50 px/cm, paire à 18 px → « 0,40 cm », dans les deux ordres."""
    a = dossier(tmp_path, "a", {"R": (100, 100)}, largeur_cm=25, hauteur_cm=15)
    b = dossier(tmp_path, "b", {"S": (118, 100)}, largeur_cm=20, hauteur_cm=12)
    code, sortie, _ = lancer(capsys, *[a, b][::ordre])
    assert code == 0
    assert "0,40 cm" in sortie


def test_liste_les_reperes_restes_sans_paire(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-42, REQ-44, CA-43 : 14 repères contre 12, tous à moins de 20 px → « 100 % » (12 sur 12),
    « stable », et les 2 repères de l'analyse 1 restés sans paire, avec leur nom."""
    premiers, seconds = decales([3] * 12)
    premiers |= {"genou": (900.0, 500.0), "talon": (950.0, 550.0)}
    code, sortie, _ = lancer(
        capsys, dossier(tmp_path, "a", premiers), dossier(tmp_path, "b", seconds)
    )
    assert code == 0
    assert "100 %" in sortie
    assert "12 paires sur 12" in sortie
    assert "Conclusion : stable" in sortie
    assert "repère genou" in sortie
    assert "repère talon" in sortie


def test_affiche_les_deux_cadres_quand_ils_different(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-46, CA-45 : cadres (0, 0, 1000, 600) et (10, 0, 1000, 600) → les deux cadres affichés."""
    a = dossier(tmp_path, "a", {"R": (100, 100)})
    b = dossier(tmp_path, "b", {"S": (103, 100)}, cadre=(10, 0, 1000, 600), largeur_cm=24.75)
    code, sortie, _ = lancer(capsys, a, b)
    assert code == 0
    conclusion = next(ligne for ligne in sortie.splitlines() if ligne.startswith("Conclusion"))
    assert "(0, 0, 1000, 600)" in conclusion
    assert "(10, 0, 1000, 600)" in conclusion


def test_n_affiche_pas_les_cadres_quand_ils_sont_identiques(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-46 : sans écart de cadre, la conclusion est seule."""
    code, sortie, _ = lancer(
        capsys,
        dossier(tmp_path, "a", {"R": (100, 100)}),
        dossier(tmp_path, "b", {"S": (103, 100)}),
    )
    assert code == 0
    assert "(0, 0, 1000, 600)" not in sortie


def test_s_arrete_quand_les_cases_different(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-45, CA-44 : des fichiers de case différents d'un octet → erreur, rien sur la sortie."""
    code, sortie, erreur = lancer(
        capsys,
        dossier(tmp_path, "a", {"R": (100, 100)}, case=b"case-1"),
        dossier(tmp_path, "b", {"S": (103, 100)}, case=b"case-2"),
    )
    assert code != 0
    assert sortie == ""
    assert "n'analysent pas la même case" in erreur


@pytest.mark.parametrize("vide", ["premier", "second"])
def test_s_arrete_quand_une_analyse_n_a_aucun_repere(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], vide: str
) -> None:
    """REQ-47, CA-46 : l'analyse sans repère est nommée par son dossier, `case-1-relance`."""
    avec = dossier(tmp_path, "case-1", {"R": (100, 100)})
    sans = dossier(tmp_path, "case-1-relance", {})
    code, sortie, erreur = lancer(capsys, *([sans, avec] if vide == "premier" else [avec, sans]))
    assert code != 0
    assert sortie == ""
    assert "case-1-relance" in erreur
    assert "aucun repère" in erreur


@pytest.mark.parametrize("nombre", [0, 1, 3])
def test_refuse_un_autre_nombre_de_dossiers(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], nombre: int
) -> None:
    """REQ-40 : deux dossiers d'analyse, pas plus, pas moins ; sinon l'usage, en erreur."""
    dossiers = [dossier(tmp_path, f"d{i}", {"R": (100, 100)}) for i in range(nombre)]
    code, sortie, erreur = lancer(capsys, *dossiers)
    assert code == 2
    assert sortie == ""
    assert "Usage : pas-a-pas-stabilite" in erreur


def test_s_arrete_quand_l_analyse_manque(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-40 : un dossier d'analyse sans analyse.json → arrêt qui le nomme, rien sur la sortie."""
    a = dossier(tmp_path, "a", {"R": (100, 100)})
    b = dossier(tmp_path, "b", {"S": (103, 100)})
    (b / "analyse.json").unlink()
    code, sortie, erreur = lancer(capsys, a, b)
    assert code == 1
    assert sortie == ""
    assert str(b) in erreur
