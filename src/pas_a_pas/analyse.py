"""Lire et valider une analyse : cadre, échelle (px → cm), repères et lignes de séparation.

La règle d'échelle n'existe qu'ici (technical.md §2). Ce module n'importe rien du paquet : il est
copié tel quel à côté du moteur dans un dossier d'analyse, où le moteur l'importe à plat.
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


class AnalyseInvalide(ValueError):
    """Analyse refusée ; le message, en français, dit quoi corriger."""


@dataclass(frozen=True)
class Cadre:
    """Rectangle de la case reproduit sur la feuille, en pixels de la case, avec sa taille en cm."""

    x0: float
    y0: float
    x1: float
    y1: float
    largeur_cm: float
    hauteur_cm: float


def echelle(cadre: Cadre) -> float:
    """Pixels de la case par cm de feuille : moyenne des échelles en largeur et en hauteur."""
    return ((cadre.x1 - cadre.x0) / cadre.largeur_cm + (cadre.y1 - cadre.y0) / cadre.hauteur_cm) / 2


@dataclass(frozen=True)
class Separation:
    """Ligne de séparation : polyligne ouverte, en pixels de la case, qui coupe un aplat."""

    nom: str
    points: tuple[tuple[float, float], ...]


@dataclass(frozen=True)
class Repere:
    """Point de la pose, en pixels de la case, avec un identifiant et un nom."""

    id: str
    nom: str
    x: float
    y: float


@dataclass(frozen=True)
class Analyse:
    """Ce que le moteur et le script de stabilité lisent d'une analyse, au-delà du JSON brut."""

    cadre: Cadre
    reperes: tuple[Repere, ...]
    separations: tuple[Separation, ...]


def lire_analyse(donnees: Mapping[str, Any]) -> Analyse:
    """Lit une analyse décodée du JSON ; un champ `reperes` ou `separations` absent vaut aucun."""
    c = donnees["cadre"]
    cadre = Cadre(
        x0=c["x0"],
        y0=c["y0"],
        x1=c["x1"],
        y1=c["y1"],
        largeur_cm=c["largeur_cm"],
        hauteur_cm=c["hauteur_cm"],
    )
    reperes = tuple(
        Repere(id=r["id"], nom=r["nom"], x=r["x"], y=r["y"]) for r in donnees.get("reperes", [])
    )
    separations = tuple(
        Separation(nom=s["nom"], points=tuple((x, y) for x, y in s["points"]))
        for s in donnees.get("separations", [])
    )
    for separation in separations:
        if len(separation.points) < 2:
            raise AnalyseInvalide(
                f"La ligne de séparation « {separation.nom} » compte "
                f"{len(separation.points)} point(s) : il en faut au moins deux."
            )
    return Analyse(cadre=cadre, reperes=reperes, separations=separations)
