"""Stabilité d'une analyse : apparier les repères de deux analyses de la même case et conclure.

Cœur pur (technical.md §2, §4.6) : rien ici ne lit de fichier.
"""

from dataclasses import dataclass
from math import dist

from scipy.optimize import linear_sum_assignment  # type: ignore[import-untyped]

from pas_a_pas.analyse import Analyse, Repere, echelle

PROCHE_CM = 0.5
"""Une paire est proche quand ses repères sont à moins de cette distance sur la feuille."""

PART_STABLE = 0.8
"""Part des paires proches à partir de laquelle l'analyse est stable (pitch §3, P1(c))."""


@dataclass(frozen=True)
class Paire:
    """Un repère de chaque analyse, appariés par le script de stabilité."""

    repere_1: Repere
    repere_2: Repere
    distance_cm: float
    """En cm de feuille, à la moyenne des échelles des deux analyses (REQ-41)."""


def apparier(analyse_1: Analyse, analyse_2: Analyse) -> list[Paire]:
    """Apparie les repères un à un : le plus de paires proches, puis la plus petite somme (REQ-40).

    Une paire éloignée coûte sa distance plus une constante qui dépasse la somme des distances de
    n'importe quel appariement : une paire proche de plus l'emporte toujours (technical.md §4.6).
    """
    px_par_cm = (echelle(analyse_1.cadre) + echelle(analyse_2.cadre)) / 2
    distances = [
        [dist((r1.x, r1.y), (r2.x, r2.y)) / px_par_cm for r2 in analyse_2.reperes]
        for r1 in analyse_1.reperes
    ]
    plus_grande = max((d for ligne in distances for d in ligne), default=0.0)
    eloignee = 1 + min(len(analyse_1.reperes), len(analyse_2.reperes)) * plus_grande
    couts = [[d if d < PROCHE_CM else eloignee + d for d in ligne] for ligne in distances]
    lignes, colonnes = linear_sum_assignment(couts)
    return [
        Paire(analyse_1.reperes[i], analyse_2.reperes[j], distances[i][j])
        for i, j in zip(lignes, colonnes, strict=True)
    ]


def part_proche(paires: list[Paire]) -> float:
    """Part des paires à moins de 0,5 cm, entre 0 et 1 (REQ-42)."""
    return sum(paire.distance_cm < PROCHE_CM for paire in paires) / len(paires)


def stable(paires: list[Paire]) -> bool:
    """« Stable » dès 80 % des paires à moins de 0,5 cm, « instable » sinon (REQ-43)."""
    return part_proche(paires) >= PART_STABLE
