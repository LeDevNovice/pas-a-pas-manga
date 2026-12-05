"""Découper les aplats le long des lignes de séparation (technical.md §4.1).

Fonction pure : ni fichier, ni horloge. Ce module n'importe rien du paquet : il est copié tel quel
dans `outils/` d'un dossier d'analyse, où le moteur l'importe à plat.
"""

from collections.abc import Iterable, Sequence

import cv2
import numpy as np
import numpy.typing as npt

Masque = npt.NDArray[np.bool_]


def decouper_aplats(
    aplats: Masque, separations: Iterable[Sequence[tuple[float, float]]]
) -> list[Masque]:
    """Les aplats, chacun découpé en morceaux d'aplat par les lignes de séparation.

    Les lignes sont tracées sur 1 px en connexité 4 ; un aplat qu'elles coupent donne ses morceaux,
    comptés en connexité 8 (REQ-10). Chaque pixel de l'aplat situé sous une ligne va au morceau
    voisin le plus proche, au plus grand à égalité de distance (REQ-12). Un aplat que les lignes
    ne coupent pas en morceaux disjoints reste entier (REQ-18).
    """
    trace = tracer(separations, aplats.shape)
    morceaux: list[Masque] = []
    for aplat in composantes(aplats):
        morceaux += couper(aplat, trace)
    return morceaux


def composantes(masque: Masque) -> list[Masque]:
    """Les composantes du masque en connexité 8."""
    n, etiquettes = cv2.connectedComponents(masque.astype(np.uint8), connectivity=8)
    return [etiquettes == i for i in range(1, n)]


def distance(morceau: Masque) -> npt.NDArray[np.float32]:
    """Distance euclidienne exacte de chaque pixel au morceau."""
    carte = cv2.distanceTransform((~morceau).astype(np.uint8), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
    return np.asarray(carte, dtype=np.float32)


def tracer(separations: Iterable[Sequence[tuple[float, float]]], forme: tuple[int, ...]) -> Masque:
    """Les pixels sous les lignes de séparation : chaque segment tracé sur 1 px, en connexité 4."""
    trace = np.zeros(forme, np.uint8)
    for points in separations:
        sommets = [(round(x), round(y)) for x, y in points]
        for debut, fin in zip(sommets, sommets[1:], strict=False):
            cv2.line(trace, debut, fin, (1,), thickness=1, lineType=cv2.LINE_4)
    return trace.astype(bool)


def couper(aplat: Masque, trace: Masque) -> list[Masque]:
    """Les morceaux d'un aplat, ou l'aplat entier si la trace ne le coupe pas."""
    morceaux = composantes(aplat & ~trace)
    n = len(morceaux)
    if n < 2:
        return [aplat]
    tailles = [int(m.sum()) for m in morceaux]
    distances = np.stack([distance(m) for m in morceaux])
    sous_la_ligne = aplat & trace
    # À égalité de distance, le premier de la liste triée du plus grand au plus petit l'emporte.
    ordre = sorted(range(n), key=lambda k: -tailles[k])
    plus_proche = np.array(ordre)[np.argmin(distances[ordre], axis=0)]
    for k, morceau in enumerate(morceaux):
        morceau |= sous_la_ligne & (plus_proche == k)
    return morceaux
