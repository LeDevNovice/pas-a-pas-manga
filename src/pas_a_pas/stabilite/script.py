"""Commande `pas-a-pas-stabilite <dossier_analyse_1> <dossier_analyse_2>` : lit, apparie, affiche.

Un dossier d'analyse porte la case dans `case.jpg` et l'analyse dans `analyse.json`, les noms que
lit le moteur figé. Erreurs selon technical.md §4.5 : message en français sur la sortie d'erreur,
code différent de 0, rien sur la sortie standard.
"""

import json
import sys
from collections.abc import Sequence
from pathlib import Path

from pas_a_pas.analyse import Analyse, AnalyseInvalide, Cadre, lire_analyse
from pas_a_pas.stabilite import PROCHE_CM, apparier, stable

CASE = "case.jpg"
ANALYSE = "analyse.json"


class Arret(Exception):
    """Le script s'arrête ; le message dit pourquoi."""


def nombre(valeur: float) -> str:
    """Un nombre écrit à la française, sans décimale inutile : « 1000 », « 24,75 »."""
    return str(int(valeur)) if valeur == int(valeur) else str(valeur).replace(".", ",")


def centimetres(valeur: float) -> str:
    """Une distance au centième de cm, à la française : « 0,40 cm »."""
    return f"{valeur:.2f} cm".replace(".", ",")


def cadre_lisible(cadre: Cadre) -> str:
    """« (x0, y0, x1, y1) pour largeur × hauteur cm », en pixels de la case."""
    coins = ", ".join(nombre(v) for v in (cadre.x0, cadre.y0, cadre.x1, cadre.y1))
    return f"({coins}) pour {nombre(cadre.largeur_cm)} × {nombre(cadre.hauteur_cm)} cm"


def case(dossier: Path) -> bytes:
    """Les octets du fichier de case du dossier d'analyse."""
    try:
        return (dossier / CASE).read_bytes()
    except OSError as erreur:
        raise Arret(f"Case illisible dans le dossier d'analyse {dossier} : {erreur!r}") from erreur


def lire(dossier: Path) -> Analyse:
    """L'analyse du dossier, qui doit porter au moins un repère (REQ-47)."""
    try:
        analyse = lire_analyse(json.loads((dossier / ANALYSE).read_text(encoding="utf-8")))
    except AnalyseInvalide as erreur:
        raise Arret(f"Analyse refusée dans le dossier d'analyse {dossier} : {erreur}") from erreur
    except (OSError, ValueError, KeyError, TypeError) as erreur:
        raise Arret(
            f"Analyse illisible dans le dossier d'analyse {dossier} : {erreur!r}"
        ) from erreur
    if not analyse.reperes:
        raise Arret(f"L'analyse du dossier d'analyse {dossier} ne contient aucun repère.")
    return analyse


def rapport(dossiers: Sequence[Path]) -> list[str]:
    """Les lignes à afficher ; lève Arret, avant toute ligne, si la comparaison est vide de sens."""
    if case(dossiers[0]) != case(dossiers[1]):
        raise Arret(
            f"Les dossiers d'analyse {dossiers[0]} et {dossiers[1]} n'analysent pas la même case "
            f"(leurs fichiers {CASE} diffèrent)."
        )
    analyses = [lire(dossier) for dossier in dossiers]
    paires = apparier(analyses[0], analyses[1])
    lignes = [
        f"{paire.repere_1.id} – {paire.repere_2.id} : {centimetres(paire.distance_cm)}"
        for paire in paires
    ]
    proches = sum(paire.distance_cm < PROCHE_CM for paire in paires)
    # Division entière : la part affichée n'atteint pas 80 % quand la conclusion est « instable ».
    lignes.append(
        f"Paires à moins de 0,5 cm : {proches * 100 // len(paires)} % "
        f"({proches} paires sur {len(paires)})"
    )
    conclusion = f"Conclusion : {'stable' if stable(paires) else 'instable'}"
    if analyses[0].cadre != analyses[1].cadre:
        conclusion += " ; cadres différents : " + " et ".join(
            f"{dossier} {cadre_lisible(analyse.cadre)}"
            for dossier, analyse in zip(dossiers, analyses, strict=True)
        )
    lignes.append(conclusion)
    # Par identité : deux repères égaux d'une même analyse restent distincts.
    apparies = {id(p.repere_1) for p in paires} | {id(p.repere_2) for p in paires}
    lignes += [
        f"Sans paire (dossier d'analyse {dossier}) : {repere.id}, {repere.nom}"
        for dossier, analyse in zip(dossiers, analyses, strict=True)
        for repere in analyse.reperes
        if id(repere) not in apparies
    ]
    return lignes


def main(arguments: Sequence[str] | None = None) -> int:
    """Affiche les paires, la part des paires proches et la conclusion ; 0 si tout va bien."""
    dossiers = [Path(d) for d in (sys.argv[1:] if arguments is None else arguments)]
    if len(dossiers) != 2:
        print(
            "Usage : pas-a-pas-stabilite <dossier_analyse_1> <dossier_analyse_2>", file=sys.stderr
        )
        return 2
    try:
        lignes = rapport(dossiers)
    except Arret as arret:
        print(arret, file=sys.stderr)
        return 1
    print("\n".join(lignes))
    return 0
