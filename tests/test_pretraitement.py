"""Le prétraitement de la case : bulles, masque du texte, trames et composantes (M4.5 ; REQ-65).

Case de test entière de product.md §4 (appétit 2), la même que `test_elements.py` : case blanche de
300 × 200 px ; rectangle noir plein `p1` x = 40 à 99, y = 60 à 159 (6 000 px) ; texte `t1`,
segment y = 30, x = 130 à 169 (40 px) ; bulle `b1`, contour d'un pixel du rectangle x = 120 à 179,
y = 10 à 49 (196 px) ; rectangle noir plein `p2` x = 200 à 239, y = 80 à 159 (3 200 px) ; trame
`tr1`, points isolés aux x multiples de 4 de 0 à 296 et y = 184, 188, 192, 196 (300 px). Encre :
9 736 px.

Les boîtes englobantes portent leurs bornes comprises, comme le texte de CA-65.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import numpy.typing as npt
from PIL import Image

import pas_a_pas.moteur
import pas_a_pas.pretraitement
from pas_a_pas.pretraitement import Boite, pretraiter

Masque = npt.NDArray[np.bool_]

LARGEUR, HAUTEUR = 300, 200


def bloc(x0: int, x1: int, y0: int, y1: int) -> Masque:
    """Les pixels de x0 à x1 et de y0 à y1, bornes comprises."""
    masque = np.zeros((HAUTEUR, LARGEUR), bool)
    masque[y0 : y1 + 1, x0 : x1 + 1] = True
    return masque


def contour(x0: int, x1: int, y0: int, y1: int) -> Masque:
    """Le contour d'un pixel du rectangle de x0 à x1 et de y0 à y1."""
    return bloc(x0, x1, y0, y1) & ~bloc(x0 + 1, x1 - 1, y0 + 1, y1 - 1)


P1 = bloc(40, 99, 60, 159)
P2 = bloc(200, 239, 80, 159)
B1 = contour(120, 179, 10, 49)
T1 = bloc(130, 169, 30, 30)
TR1 = np.zeros((HAUTEUR, LARGEUR), bool)
TR1[184:197:4, 0:297:4] = True
ENCRE = P1 | P2 | B1 | T1 | TR1


def case(encre: Masque) -> npt.NDArray[np.uint8]:
    """La case en niveaux de gris : encre noire sur fond blanc."""
    return np.where(encre, 0, 255).astype(np.uint8)


def test_ca65_la_bulle_a_pour_boite_x_120_a_179_y_10_a_49() -> None:
    """REQ-65 · CA-65 : la seule bulle de la case de test entière est celle de `b1` ; les
    rectangles pleins et les points de la trame n'en sont pas."""
    assert pretraiter(case(ENCRE)).bulles == [Boite(x0=120, y0=10, x1=179, y1=49)]


def test_ca65_le_masque_du_texte_est_l_encre_dans_la_bulle() -> None:
    """REQ-65 · CA-65 : le masque du texte contient les 40 px de `t1` et aucune autre encre :
    ni le contour de la bulle, ni les personnages, ni la trame."""
    masque = pretraiter(case(ENCRE)).masque_texte
    assert masque.shape == (HAUTEUR, LARGEUR)
    assert np.array_equal(masque, T1)


def test_ca65_une_trame_dans_la_bande_y_184_a_196() -> None:
    """REQ-65 · CA-65 : les 300 points de `tr1` forment une seule trame, de x = 0 à 296 et de
    y = 184 à 196."""
    assert pretraiter(case(ENCRE)).trames == [Boite(x0=0, y0=184, x1=296, y1=196)]


def test_ca65_la_liste_des_composantes() -> None:
    """REQ-65 · CA-65 : une composante par ensemble connexe d'encre : `p1`, `p2`, `b1`, `t1` et
    les 300 points de `tr1`, soit 304 composantes qui couvrent les 9 736 px d'encre."""
    composantes = pretraiter(case(ENCRE)).composantes
    assert len(composantes) == 304
    assert sum(c.pixels for c in composantes) == 9736
    par_boite = {c.boite: c.pixels for c in composantes}
    assert par_boite[Boite(x0=40, y0=60, x1=99, y1=159)] == 6000
    assert par_boite[Boite(x0=200, y0=80, x1=239, y1=159)] == 3200
    assert par_boite[Boite(x0=120, y0=10, x1=179, y1=49)] == 196
    assert par_boite[Boite(x0=130, y0=30, x1=169, y1=30)] == 40
    assert par_boite[Boite(x0=296, y0=196, x1=296, y1=196)] == 1


def test_req65_une_petite_boucle_n_est_pas_une_bulle() -> None:
    """REQ-65 : une boucle fermée de la taille d'une lettre (un « o » de 6 × 6 px) n'est pas une
    bulle, et son encre n'entre pas au masque du texte."""
    resultat = pretraiter(case(contour(10, 15, 10, 15)))
    assert resultat.bulles == []
    assert not resultat.masque_texte.any()


def test_req65_le_bord_de_la_case_n_est_pas_une_bulle() -> None:
    """REQ-65 : un trait qui fait le tour de la case enferme tout le dessin ; ce n'est pas une
    bulle, et le dessin qu'il enferme n'est pas du texte. La bulle `b1` reste seule."""
    resultat = pretraiter(case(ENCRE | contour(0, 299, 0, 199)))
    assert resultat.bulles == [Boite(x0=120, y0=10, x1=179, y1=49)]
    assert np.array_equal(resultat.masque_texte, T1)


def test_req65_quelques_points_isoles_ne_font_pas_une_trame() -> None:
    """REQ-65 : cinq points voisins ne suffisent pas à faire une trame."""
    points = np.zeros((HAUTEUR, LARGEUR), bool)
    points[100, 100:117:4] = True
    assert pretraiter(case(points)).trames == []


def test_req65_une_ligne_de_lettres_n_est_pas_une_trame() -> None:
    """REQ-65 : vingt traits de la taille d'une lettre (3 × 8 px, 24 px chacun), à 3 px l'un de
    l'autre, sont du texte et non des points de trame."""
    lettres = np.zeros((HAUTEUR, LARGEUR), bool)
    for x in range(100, 220, 6):
        lettres[100:108, x : x + 3] = True
    assert pretraiter(case(lettres)).trames == []


def test_req65_une_case_blanche_n_a_rien() -> None:
    """REQ-65 : une case sans encre n'a ni bulle, ni texte, ni trame, ni composante."""
    resultat = pretraiter(case(np.zeros((HAUTEUR, LARGEUR), bool)))
    assert resultat.bulles == []
    assert not resultat.masque_texte.any()
    assert resultat.trames == []
    assert resultat.composantes == []


def test_req65_l_outil_pretraiter_ecrit_le_pretraitement_du_dossier_d_analyse(
    tmp_path: Path,
) -> None:
    """REQ-65 : `python3 outils/pretraiter.py`, lancé dans un dossier d'analyse, écrit
    `pretraitement.json` (bulles, trames, composantes) et `masque_texte.png` (texte en noir)."""
    outils = tmp_path / "outils"
    outils.mkdir()
    for source in Path(pas_a_pas.moteur.__file__).parent.glob("*.py"):
        if source.name != "__init__.py":
            shutil.copy(source, outils / source.name)
    shutil.copy(pas_a_pas.pretraitement.__file__, outils / "pretraitement.py")
    # Contenu PNG sous le nom attendu par les outils : sans perte, les comptes restent exacts.
    Image.fromarray(case(ENCRE)).save(tmp_path / "case.jpg", format="PNG")

    resultat = subprocess.run(
        [sys.executable, "outils/pretraiter.py"], cwd=tmp_path, capture_output=True, text=True
    )

    assert resultat.returncode == 0, resultat.stderr
    assert "bulles 1" in resultat.stdout
    ecrit = json.loads((tmp_path / "pretraitement.json").read_text(encoding="utf-8"))
    assert ecrit["bulles"] == [{"x0": 120, "y0": 10, "x1": 179, "y1": 49}]
    assert ecrit["trames"] == [{"x0": 0, "y0": 184, "x1": 296, "y1": 196}]
    assert len(ecrit["composantes"]) == 304
    assert {"x0": 40, "y0": 60, "x1": 99, "y1": 159, "pixels": 6000} in ecrit["composantes"]
    masque = np.asarray(Image.open(tmp_path / "masque_texte.png").convert("L")) < 128
    assert np.array_equal(masque, T1)
