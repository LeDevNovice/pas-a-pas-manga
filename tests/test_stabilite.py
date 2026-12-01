"""Tests de pas_a_pas.stabilite : appariement des repères de deux analyses, distances, conclusion.

Échelle commune des cas (product.md, « Stabilité ») : cadre de 1000 × 600 px pour 25 × 15 cm, soit
40 px/cm ; 0,5 cm = 20 px.
"""

from typing import Any

import pytest

from pas_a_pas.analyse import Analyse, Repere, lire_analyse
from pas_a_pas.stabilite import Paire, apparier, part_proche, stable

Points = dict[str, tuple[float, float]]


def analyse(reperes: Points, largeur_cm: float = 25, hauteur_cm: float = 15) -> Analyse:
    donnees: dict[str, Any] = {
        "cadre": {
            "x0": 0,
            "y0": 0,
            "x1": 1000,
            "y1": 600,
            "largeur_cm": largeur_cm,
            "hauteur_cm": hauteur_cm,
        },
        "reperes": [
            {"id": ident, "nom": f"repère {ident}", "x": x, "y": y}
            for ident, (x, y) in reperes.items()
        ],
    }
    return lire_analyse(donnees)


def test_lit_les_reperes() -> None:
    """REQ-40 : les repères de l'analyse sont lus, identifiant, nom et position, dans l'ordre."""
    lue = analyse({"A": (100, 100), "B": (119.5, 100)})
    assert lue.reperes == (
        Repere(id="A", nom="repère A", x=100, y=100),
        Repere(id="B", nom="repère B", x=119.5, y=100),
    )


def ids(paires: list[Paire]) -> set[tuple[str, str]]:
    return {(paire.repere_1.id, paire.repere_2.id) for paire in paires}


def test_apparie_chaque_repere_a_son_voisin() -> None:
    """REQ-40, CA-40 : les repères sont appariés un à un, dans n'importe quel ordre."""
    analyse_1 = analyse({"R1": (100, 100), "R2": (200, 100), "R3": (300, 300)})
    analyse_2 = analyse({"S1": (298, 303), "S2": (103, 104), "S3": (205, 100)})
    assert ids(apparier(analyse_1, analyse_2)) == {("R1", "S2"), ("R2", "S3"), ("R3", "S1")}


def test_maximise_les_paires_proches_avant_la_somme() -> None:
    """REQ-40, CA-47 : le plus de paires à moins de 0,5 cm d'abord, même à plus grande somme.

    A–Y, B–X ne fait que 36,4 px en tout mais une seule paire proche ; A–X (17,7 px) et B–Y (19 px)
    en font deux.
    """
    analyse_1 = analyse({"A": (100, 100), "B": (119, 100)})
    analyse_2 = analyse({"Y": (100, 100), "X": (83, 105)})
    assert ids(apparier(analyse_1, analyse_2)) == {("A", "X"), ("B", "Y")}


def test_une_paire_a_0_5_cm_tout_juste_n_est_pas_proche() -> None:
    """REQ-40 : une paire à 20 px (0,5 cm) tout juste ne compte pas parmi les paires proches.

    A–X et B–Y, à 20 px chacune, ne font aucune paire proche ; A–Y (0 px) en fait une, avec B–X.
    """
    analyse_1 = analyse({"A": (100, 100), "B": (120, 100)})
    analyse_2 = analyse({"Y": (100, 100), "X": (80, 100)})
    assert ids(apparier(analyse_1, analyse_2)) == {("A", "Y"), ("B", "X")}


def test_a_nombre_egal_de_paires_proches_minimise_la_somme() -> None:
    """REQ-40 : à nombre égal de paires proches, l'appariement de plus petite somme des distances.

    Aucune paire n'est proche : A–Y et B–X (100 px chacune) l'emportent sur A–X et B–Y (141 px).
    """
    analyse_1 = analyse({"A": (0, 0), "B": (100, 0)})
    analyse_2 = analyse({"X": (100, 100), "Y": (0, 100)})
    assert ids(apparier(analyse_1, analyse_2)) == {("A", "Y"), ("B", "X")}


def test_apparie_au_plus_une_fois_chaque_repere() -> None:
    """REQ-40 : avec plus de repères d'un côté, chaque repère sert au plus une fois.

    C est à 5 px de X comme de Y, mais n'entre que dans une paire : une seule paire proche est
    possible, et A–X, C–Y (50 px en tout) l'emporte sur C–X, A–Y (60 px). B reste sans paire.
    """
    analyse_1 = analyse({"A": (0, 0), "C": (50, 0), "B": (500, 0)})
    analyse_2 = analyse({"X": (45, 0), "Y": (55, 0)})
    assert ids(apparier(analyse_1, analyse_2)) == {("A", "X"), ("C", "Y")}


def test_mesure_la_paire_en_cm_a_l_echelle_moyenne() -> None:
    """REQ-41, CA-41 : 18 px à 40 et 50 px/cm (moyenne 45) font 0,40 cm, dans les deux ordres."""
    a_40 = analyse({"A": (100, 100)})
    a_50 = analyse({"B": (118, 100)}, largeur_cm=20, hauteur_cm=12)
    assert [paire.distance_cm for paire in apparier(a_40, a_50)] == [pytest.approx(0.40)]
    assert [paire.distance_cm for paire in apparier(a_50, a_40)] == [pytest.approx(0.40)]


def paires_decalees(decalages_px: list[float]) -> list[Paire]:
    """Cinq repères espacés de 200 px ; le second relevé décale chacun de son décalage en x."""
    xs = [100 + 200 * i for i in range(len(decalages_px))]
    analyse_1 = analyse({f"R{i}": (x, 100) for i, x in enumerate(xs)})
    analyse_2 = analyse(
        {f"S{i}": (x + d, 100) for i, (x, d) in enumerate(zip(xs, decalages_px, strict=True))}
    )
    return apparier(analyse_1, analyse_2)


@pytest.mark.parametrize(
    ("decalages_px", "part", "conclusion"),
    [([5, 10, 19, 15, 30], 0.8, True), ([5, 10, 20, 15, 30], 0.6, False)],
    ids=["80 % stable", "20 px tout juste, 60 % instable"],
)
def test_part_des_paires_proches_et_conclusion(
    decalages_px: list[float], part: float, conclusion: bool
) -> None:
    """REQ-42, REQ-43, CA-42 : part des paires à moins de 0,5 cm (20 px) ; « stable » dès 80 %."""
    paires = paires_decalees(decalages_px)
    assert part_proche(paires) == pytest.approx(part)
    assert stable(paires) is conclusion
