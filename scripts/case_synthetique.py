"""Génère la case synthétique de 4 000 × 1 910 px et son analyse (REQ-52, CA-52).

La case est une grille de 10 × 2 cellules, une partie par cellule (rangée du haut : groupe `tete`,
rangée du bas : `corps`), comme les quelque vingt parties d'une vraie analyse (l'exemple en a 19).
Chaque cellule porte des traits (une ellipse, des courbes), un aplat et un champ de hachures ;
trois aplats par rangée sont à cheval sur deux cellules, coupés par une ligne de séparation ; un
bloc de faux texte, en haut à gauche, est une zone à omettre. Le dessin est déterministe : la
même case à chaque appel.
"""

import json
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image

LARGEUR, HAUTEUR = 4000, 1910
COLONNES, RANGEES = 10, 2
CELLULE_X, CELLULE_Y = LARGEUR // COLONNES, HAUTEUR // RANGEES
NOIR = (0,)
# Bords de cellule (en colonnes) où l'aplat est à cheval et qu'une ligne de séparation suit.
BORDS_COUPES = (2, 5, 8)
TITRES = {"tete": "La tête", "corps": "Le corps"}


def _rect(x0: int, y0: int, x1: int, y1: int) -> list[list[int]]:
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def _dessiner(gris: np.ndarray[Any, np.dtype[np.uint8]]) -> None:
    for rangee in range(RANGEES):
        for colonne in range(COLONNES):
            x0, y0 = colonne * CELLULE_X, rangee * CELLULE_Y
            cx, cy = x0 + CELLULE_X // 2, y0 + CELLULE_Y // 2
            cv2.ellipse(gris, (cx, cy - 150), (140, 200), 0, 0, 360, NOIR, 6)
            for k in range(4):
                courbe = np.array(
                    [
                        [x0 + 40 + 80 * k + 20 * j, y0 + 520 + 60 * j + (j % 2) * 30]
                        for j in range(6)
                    ]
                )
                cv2.polylines(gris, [courbe.astype(np.int32)], False, NOIR, 4)
            ax = x0 + CELLULE_X if colonne + 1 in BORDS_COUPES else cx
            cv2.ellipse(gris, (ax, cy + 300), (90, 60), 0, 0, 360, NOIR, -1)
            for hx in range(x0 + 60, x0 + CELLULE_X - 60, 10):
                for hy in range(y0 + CELLULE_Y - 140, y0 + CELLULE_Y - 40, 24):
                    cv2.line(gris, (hx, hy + 10), (hx + 6, hy), NOIR, 2)
    for ligne in range(6):
        gris[40 + 30 * ligne : 56 + 30 * ligne, 30:330:12] = NOIR


def _analyse() -> dict[str, Any]:
    parties = []
    for rangee, groupe in enumerate(("tete", "corps")):
        for colonne in range(COLONNES):
            x0, y0 = colonne * CELLULE_X, rangee * CELLULE_Y
            parties.append(
                {
                    "id": f"{groupe}_{colonne + 1}",
                    "titre": f"{TITRES[groupe]}, cellule {colonne + 1}",
                    "groupe": groupe,
                    "polygones": [_rect(x0, y0, x0 + CELLULE_X - 1, y0 + CELLULE_Y - 1)],
                    "garder_petits_traits": colonne % 2 == 0,
                    "texte": f"<ul><li>Dessine la cellule à {{X:{x0}}} cm du bord.</li></ul>",
                    "pourquoi": "Une partie à la fois.",
                }
            )
    ids = [p["id"] for p in parties]
    milieu = len(ids) // 2
    return {
        "personnage": {"nom": "Case synthétique", "polygones": [_rect(0, 0, LARGEUR, HAUTEUR)]},
        "a_omettre": [_rect(20, 30, 340, 230)],
        "separations": [
            {"nom": f"bord {c}", "points": [[c * CELLULE_X, 0], [c * CELLULE_X, HAUTEUR]]}
            for c in BORDS_COUPES
        ],
        "cadre": {
            "x0": 0,
            "y0": 0,
            "x1": LARGEUR,
            "y1": HAUTEUR,
            "largeur_cm": 27.5,
            "hauteur_cm": 13.13,
            "feuille": "A4 paysage",
        },
        "preparation": "<ul><li>Prépare une feuille A4 en paysage.</li></ul>",
        "masses": [
            {"nom": "haut", "polygone": _rect(0, 0, LARGEUR - 1, CELLULE_Y - 1)},
            {"nom": "bas", "polygone": _rect(0, CELLULE_Y, LARGEUR - 1, HAUTEUR - 1)},
        ],
        "axes": [{"nom": "milieu", "points": [[0, CELLULE_Y], [LARGEUR, CELLULE_Y]]}],
        "texte_masses": "<ul><li>Deux bandes.</li></ul>",
        "reperes": [
            {"id": chr(ord("A") + c), "nom": f"centre {c + 1}", "x": c * 800 + 200, "y": 327}
            for c in range(5)
        ],
        "tete": {
            "cercles": [{"cx": c * CELLULE_X + 200, "cy": 327, "r": 140} for c in range(COLONNES)],
            "texte": "<ul><li>Les ellipses du haut.</li></ul>",
        },
        "corps": {
            "lignes": [{"nom": "axe", "points": [[200, CELLULE_Y], [3800, HAUTEUR - 1]]}],
            "texte": "<ul><li>Les ellipses du bas.</li></ul>",
        },
        "controles": {
            f"c{n}": {
                "titre": f"Contrôle n° {n}",
                "mesures": [
                    {"texte": "AE : {D:200,327,3400,327} cm", "lignes": [[200, 327], [3400, 327]]}
                ],
            }
            for n in (1, 2, 3)
        },
        "parties": parties,
        "sequence_croquis": ids[:milieu] + ["controle:c3"] + ids[milieu:],
        "pourquoi": {"masses": "Le grand d'abord.", "reperes": "Des points sûrs."},
    }


def generer_case_synthetique(dossier: Path) -> tuple[Path, Path]:
    """Écrit `case.png` (4 000 × 1 910 px, RGB) et `analyse.json` dans `dossier` ; rend leurs
    chemins."""
    gris = np.full((HAUTEUR, LARGEUR), 255, np.uint8)
    _dessiner(gris)
    case = dossier / "case.png"
    Image.fromarray(gris).convert("RGB").save(case)
    analyse = dossier / "analyse.json"
    analyse.write_text(json.dumps(_analyse(), ensure_ascii=False), encoding="utf8")
    return case, analyse
