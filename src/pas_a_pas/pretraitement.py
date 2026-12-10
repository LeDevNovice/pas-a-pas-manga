"""Prétraitement de la case (REQ-65) : bulles, masque du texte, trames et composantes."""

from dataclasses import dataclass

import numpy as np
import numpy.typing as npt
from scipy import ndimage  # type: ignore[import-untyped]

HUIT_VOISINS = np.ones((3, 3), bool)
# Une bulle enferme au moins 20 × 20 px : une lettre fermée (« o », « e ») n'en est pas une.
INTERIEUR_MIN_BULLE = 400
# Une bulle couvre moins de la moitié de la case : un trait qui en fait le tour n'en est pas une.
PART_MAX_BULLE = 0.5
# Une trame : au moins 20 points d'au plus 16 px chacun, séparés de 4 px de blanc au plus.
PIXELS_MAX_POINT = 16
POINTS_MIN_TRAME = 20
ECART_MAX_POINTS = 4


@dataclass(frozen=True)
class Boite:
    """Boîte englobante, bornes comprises."""

    x0: int
    y0: int
    x1: int
    y1: int


@dataclass(frozen=True)
class Composante:
    """Ensemble connexe de pixels d'encre : sa boîte englobante et son nombre de pixels."""

    boite: Boite
    pixels: int


@dataclass(frozen=True)
class Pretraitement:
    bulles: list[Boite]
    masque_texte: npt.NDArray[np.bool_]
    trames: list[Boite]
    composantes: list[Composante]


def pretraiter(case: npt.NDArray[np.uint8]) -> Pretraitement:
    """Le prétraitement d'une case en niveaux de gris, sans lire ni écrire de fichier."""
    encre = case < 128
    etiquettes, _ = ndimage.label(encre, structure=HUIT_VOISINS)
    pixels = np.bincount(etiquettes.ravel())
    composantes: list[Composante] = []
    bulles: list[Boite] = []
    masque_texte = np.zeros_like(encre)
    for i, (y, x) in enumerate(ndimage.find_objects(etiquettes), start=1):
        boite = Boite(x.start, y.start, x.stop - 1, y.stop - 1)
        composantes.append(Composante(boite, int(pixels[i])))
        if (x.stop - x.start) * (y.stop - y.start) >= PART_MAX_BULLE * encre.size:
            continue
        trait = etiquettes[y, x] == i
        interieur = ndimage.binary_fill_holes(trait) & ~trait
        if interieur.sum() >= INTERIEUR_MIN_BULLE:
            bulles.append(boite)
            masque_texte[y, x] |= interieur & encre[y, x]
    return Pretraitement(
        bulles=bulles,
        masque_texte=masque_texte,
        trames=_trames(etiquettes, composantes),
        composantes=composantes,
    )


def _trames(etiquettes: npt.NDArray[np.int32], composantes: list[Composante]) -> list[Boite]:
    """Les boîtes des groupes de points voisins assez nombreux pour faire une trame."""
    ids_points = [i for i, c in enumerate(composantes, start=1) if c.pixels <= PIXELS_MAX_POINT]
    points = np.isin(etiquettes, ids_points)
    cote = ECART_MAX_POINTS + 1
    groupes, _ = ndimage.label(ndimage.binary_dilation(points, structure=np.ones((cote, cote))))
    trames: list[Boite] = []
    for g, (y, x) in enumerate(ndimage.find_objects(groupes), start=1):
        dans_le_groupe = points[y, x] & (groupes[y, x] == g)
        if np.unique(etiquettes[y, x][dans_le_groupe]).size >= POINTS_MIN_TRAME:
            ys, xs = np.nonzero(dans_le_groupe)
            trames.append(
                Boite(
                    int(x.start + xs.min()),
                    int(y.start + ys.min()),
                    int(x.start + xs.max()),
                    int(y.start + ys.max()),
                )
            )
    return trames
