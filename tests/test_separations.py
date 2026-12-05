"""Découpage des aplats le long des lignes de séparation (B1 ; technical.md §4.1).

Case de test commune de product.md §4 : case blanche de 200 × 100 px, rectangle noir plein de
x = 40 à 159 et y = 30 à 69 (4 800 px), ligne de séparation `nuque` de (100, 20) à (100, 80).
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
from PIL import Image

import pas_a_pas.analyse
import pas_a_pas.moteur
from pas_a_pas.moteur.separations import decouper_aplats

Masque = npt.NDArray[np.bool_]

RECTANGLE = np.zeros((100, 200), bool)
RECTANGLE[30:70, 40:160] = True
NUQUE = ((100.0, 20.0), (100.0, 80.0))


def bloc(x0: int, x1: int, y0: int, y1: int) -> Masque:
    """Les pixels de x0 à x1 et de y0 à y1, bornes comprises."""
    masque = np.zeros((100, 200), bool)
    masque[y0 : y1 + 1, x0 : x1 + 1] = True
    return masque


def pixels(masque: Masque) -> set[tuple[int, int]]:
    return {(int(y), int(x)) for y, x in np.argwhere(masque)}


def test_ca10_sans_ligne_un_seul_aplat() -> None:
    """REQ-10 CA-10 : sans ligne de séparation, le moteur trouve un aplat, le rectangle entier."""
    morceaux = decouper_aplats(RECTANGLE, [])
    assert [pixels(m) for m in morceaux] == [pixels(RECTANGLE)]


def test_ca10_nuque_coupe_le_rectangle_en_deux_morceaux() -> None:
    """REQ-10 REQ-12 CA-10 : nuque donne x = 40 à 100 (2 440 px) et x = 101 à 159 (2 360 px).

    La colonne x = 100, sous la ligne, va au plus grand des deux morceaux (60 colonnes contre 59).
    """
    morceaux = decouper_aplats(RECTANGLE, [NUQUE])
    gauche, droite = bloc(40, 100, 30, 69), bloc(101, 159, 30, 69)
    assert sorted(len(pixels(m)) for m in morceaux) == [2360, 2440]
    assert {frozenset(pixels(m)) for m in morceaux} == {
        frozenset(pixels(gauche)),
        frozenset(pixels(droite)),
    }


def test_ca12_les_morceaux_reunis_font_l_aplat() -> None:
    """REQ-12 CA-12 : avec nuque, les deux morceaux réunis comptent 4 800 px, sans recouvrement."""
    morceaux = decouper_aplats(RECTANGLE, [NUQUE])
    assert sum(len(pixels(m)) for m in morceaux) == 4800
    assert set().union(*(pixels(m) for m in morceaux)) == pixels(RECTANGLE)


def test_ca18_ligne_qui_entame_sans_couper_laisse_l_aplat_entier() -> None:
    """REQ-18 CA-18 : la ligne (100, 20)–(100, 50) entame le rectangle : un aplat de 4 800 px."""
    morceaux = decouper_aplats(RECTANGLE, [((100.0, 20.0), (100.0, 50.0))])
    assert [pixels(m) for m in morceaux] == [pixels(RECTANGLE)]


def test_ligne_en_diagonale_coupe_en_connexite_8() -> None:
    """REQ-10 : tracée en connexité 4, une ligne en diagonale coupe l'aplat en deux morceaux.

    Tracée en connexité 8, elle laisserait les deux côtés se toucher par les coins.
    """
    diagonale = ((40.0, 20.0), (100.0, 80.0))
    morceaux = decouper_aplats(RECTANGLE, [diagonale])
    assert len(morceaux) == 2
    assert sum(len(pixels(m)) for m in morceaux) == 4800


def test_deux_lignes_trois_morceaux() -> None:
    """REQ-10 REQ-12 : deux lignes, en x = 70 et x = 100, coupent le rectangle en trois morceaux.

    Avant rattachement : x = 40 à 69 (30 colonnes), 71 à 99 (29), 101 à 159 (59). La colonne 70 va
    au plus grand de ses voisins, la gauche (31 colonnes) ; la colonne 100 à la droite (60).
    """
    morceaux = decouper_aplats(RECTANGLE, [NUQUE, ((70.0, 20.0), (70.0, 80.0))])
    assert {frozenset(pixels(m)) for m in morceaux} == {
        frozenset(pixels(bloc(40, 70, 30, 69))),
        frozenset(pixels(bloc(71, 99, 30, 69))),
        frozenset(pixels(bloc(100, 159, 30, 69))),
    }


def test_pixel_sous_la_ligne_va_au_morceau_le_plus_proche_meme_plus_petit() -> None:
    """REQ-12 : l'encre sous la ligne va au morceau le plus proche, même s'il est le plus petit.

    Morceau de gauche : x = 80 à 99, y = 30 à 69 (800 px) ; de droite : x = 101 à 159, y = 50 à 69
    (1 180 px) ; la colonne x = 100, y = 30 à 69, les relie sous la ligne nuque. De y = 30 à 49,
    seul le morceau de gauche est à 1 px ; de y = 50 à 69, les deux le sont : le plus grand gagne.
    """
    aplat = bloc(80, 99, 30, 69) | bloc(100, 100, 30, 69) | bloc(101, 159, 50, 69)
    morceaux = decouper_aplats(aplat, [NUQUE])
    assert {frozenset(pixels(m)) for m in morceaux} == {
        frozenset(pixels(bloc(80, 100, 30, 49) | bloc(80, 99, 50, 69))),
        frozenset(pixels(bloc(100, 159, 50, 69))),
    }


def test_chaque_aplat_decoupe_a_part() -> None:
    """REQ-10 REQ-18 : un aplat que la ligne ne touche pas reste entier à côté des morceaux."""
    autre = bloc(170, 189, 30, 69)
    morceaux = decouper_aplats(RECTANGLE | autre, [NUQUE])
    assert len(morceaux) == 3
    assert frozenset(pixels(autre)) in {frozenset(pixels(m)) for m in morceaux}


def preparer_case(
    dossier: Path,
    separations: list[dict[str, object]],
    encre: Masque = RECTANGLE,
    sequence: tuple[str, ...] = ("cheveux", "vetement"),
) -> None:
    """Un dossier d'analyse sur la case : outils, case, analyse complète, couches calculées."""
    outils = dossier / "outils"
    outils.mkdir()
    for source in Path(pas_a_pas.moteur.__file__).parent.glob("*.py"):
        if source.name != "__init__.py":
            shutil.copy(source, outils / source.name)
    for police in Path(pas_a_pas.moteur.__file__).parent.glob("DejaVuSans-Bold.*"):
        shutil.copy(police, outils / police.name)
    shutil.copy(pas_a_pas.analyse.__file__, outils / "analyse.py")
    case = np.where(encre, 0, 255).astype(np.uint8)
    # Contenu PNG sous le nom attendu par les outils : sans perte, les comptes restent exacts.
    Image.fromarray(case).save(dossier / "case.jpg", format="PNG")
    tout = [[0, 0], [199, 0], [199, 99], [0, 99]]
    analyse = {
        "personnage": {"nom": "Test", "polygones": [tout]},
        "cadre": {"x0": 0, "y0": 0, "x1": 200, "y1": 100, "largeur_cm": 10, "hauteur_cm": 5},
        "masses": [{"nom": "bloc", "polygone": [[40, 30], [159, 30], [159, 69], [40, 69]]}],
        "reperes": [{"id": "A", "nom": "coin", "x": 40, "y": 30}],
        "tete": {"cercles": [{"cx": 70, "cy": 50, "r": 15}]},
        "corps": {"lignes": [{"nom": "ligne", "points": [[110, 30], [110, 69]]}]},
        "parties": [
            {
                "id": "cheveux",
                "titre": "Les cheveux",
                "groupe": "tete",
                "polygones": [[[0, 0], [109, 0], [109, 99], [0, 99]]],
            },
            {
                "id": "vetement",
                "titre": "Le vêtement",
                "groupe": "corps",
                "polygones": [[[110, 0], [199, 0], [199, 99], [110, 99]]],
            },
        ],
        "sequence_croquis": list(sequence),
        "separations": separations,
    }
    (dossier / "analyse.json").write_text(json.dumps(analyse), encoding="utf8")
    subprocess.run([sys.executable, "outils/couches.py"], cwd=dossier, check=True)


def lancer_moteur(dossier: Path, separations: list[dict[str, object]], expression: str) -> Any:
    """`expression` évaluée sur `E`, le Moteur d'un dossier d'analyse sur la case."""
    preparer_case(dossier, separations)
    programme = (
        "import sys, json; sys.path.insert(0, 'outils')\n"
        "import numpy as np\n"
        "from moteur import Moteur, charger, charger_couches\n"
        "E = Moteur(charger(), charger_couches())\n"
        f"print(json.dumps({expression}))\n"
    )
    resultat = subprocess.run(
        [sys.executable, "-c", programme], cwd=dossier, capture_output=True, text=True, check=True
    )
    return json.loads(resultat.stdout)


def morceaux_du_moteur(
    dossier: Path, separations: list[dict[str, object]]
) -> list[set[tuple[int, int]]]:
    """Les morceaux d'aplat du moteur, lancé dans un dossier d'analyse sur la case de test."""
    morceaux = lancer_moteur(dossier, separations, "[np.argwhere(m).tolist() for m in E.morceaux]")
    return [{(y, x) for y, x in m} for m in morceaux]


def test_ca10_le_moteur_decoupe_les_aplats_de_l_analyse(tmp_path: Path) -> None:
    """REQ-10 REQ-12 CA-10 : le moteur découpe l'aplat de la case le long de la ligne nuque."""
    morceaux = morceaux_du_moteur(tmp_path, [{"nom": "nuque", "points": [[100, 20], [100, 80]]}])
    assert sorted(morceaux, key=len) == [
        pixels(bloc(101, 159, 30, 69)),
        pixels(bloc(40, 100, 30, 69)),
    ]


def test_ca10_sans_ligne_le_moteur_garde_un_aplat(tmp_path: Path) -> None:
    """REQ-10 CA-10 : sans ligne de séparation dans l'analyse, le moteur trouve un aplat."""
    assert morceaux_du_moteur(tmp_path, []) == [pixels(RECTANGLE)]


def test_aplat_compte_en_connexite_8() -> None:
    """REQ-10 : deux blocs qui ne se touchent que par un coin forment un seul aplat."""
    aplat = bloc(40, 59, 30, 49) | bloc(60, 79, 50, 69)
    assert [pixels(m) for m in decouper_aplats(aplat, [])] == [pixels(aplat)]


def test_aplat_tout_entier_sous_la_ligne_reste_entier() -> None:
    """REQ-18 : un aplat que la ligne recouvre sans le couper en morceaux reste entier, seul.

    La colonne x = 100, y = 30 à 69, est tout entière sous nuque ; l'aplat voisin n'en prend rien.
    """
    colonne, voisin = bloc(100, 100, 30, 69), bloc(110, 129, 30, 69)
    morceaux = decouper_aplats(colonne | voisin, [NUQUE])
    assert {frozenset(pixels(m)) for m in morceaux} == {
        frozenset(pixels(colonne)),
        frozenset(pixels(voisin)),
    }


def aplats_du_moteur(dossier: Path, separations: list[dict[str, object]]) -> dict[str, Any]:
    """Les aplats que le moteur attribue à chaque partie, et son compteur d'encre non couverte."""
    donnees: dict[str, Any] = lancer_moteur(
        dossier,
        separations,
        "{'aplats': {k[7:]: np.argwhere(v).tolist() for k, v in E.M.items()"
        " if k.startswith('_aplat_')}, 'dessine': np.argwhere(np.any(list(E.M.values()), axis=0))"
        ".tolist(), 'couverture': int(E.couverture)}",
    )
    return {
        "aplats": {k: {(y, x) for y, x in v} for k, v in donnees["aplats"].items()},
        "dessine": {(y, x) for y, x in donnees["dessine"]},
        "couverture": donnees["couverture"],
    }


def test_ca11_chaque_morceau_va_a_la_partie_qui_en_contient_le_plus(tmp_path: Path) -> None:
    """REQ-11 CA-11 : avec nuque, le morceau de gauche va à cheveux, celui de droite à vetement.

    Le morceau de droite (x = 101 à 159) a 50 colonnes dans vetement et 9 dans cheveux.
    """
    aplats = aplats_du_moteur(tmp_path, [{"nom": "nuque", "points": [[100, 20], [100, 80]]}])
    assert aplats["aplats"] == {
        "cheveux": pixels(bloc(40, 100, 30, 69)),
        "vetement": pixels(bloc(101, 159, 30, 69)),
    }


def test_ca11_sans_ligne_l_aplat_entier_va_a_cheveux(tmp_path: Path) -> None:
    """REQ-11 CA-11 : sans ligne, l'aplat entier va à cheveux (70 colonnes contre 50)."""
    assert aplats_du_moteur(tmp_path, [])["aplats"] == {"cheveux": pixels(RECTANGLE)}


def test_ca17_un_morceau_de_40_px_est_dessine(tmp_path: Path) -> None:
    """REQ-17 REQ-14 CA-17 : la ligne x = 41 laisse à gauche 40 px (colonne x = 40), dessinés.

    La colonne x = 41, sous la ligne, va au morceau de droite, le plus grand ; le compteur vaut 0.
    """
    aplats = aplats_du_moteur(tmp_path, [{"nom": "x41", "points": [[41, 20], [41, 80]]}])
    colonne = pixels(bloc(40, 40, 30, 69))
    assert len(colonne) == 40
    assert colonne <= aplats["dessine"]
    # Le morceau de droite (x = 41 à 159) a 69 colonnes dans cheveux : les deux morceaux y vont.
    assert aplats["aplats"] == {"cheveux": pixels(RECTANGLE)}
    assert aplats["couverture"] == 0


def construire(
    dossier: Path,
    separations: list[dict[str, object]],
    encre: Masque = RECTANGLE,
    sequence: tuple[str, ...] = ("cheveux", "vetement"),
) -> dict[str, Any]:
    """Lance `construire.py` sur la case : sa sortie et les pixels que peignent ses étapes.

    Les étapes peignent les masques `E.M` qu'elles nomment (croquis, encre, étape en cours). Le
    cœur (`composer.py`, M3.6) passe ces noms à `encre_non_dessinee` : le programme les y relève,
    avec les masques dans l'état où le cœur les laisse, rebouchage des aplats compris.
    """
    preparer_case(dossier, separations, encre, sequence)
    programme = (
        "import sys, json, runpy\n"
        "import numpy as np\n"
        "sys.path.insert(0, 'outils')\n"
        "import moteur\n"
        "compter = moteur.Moteur.encre_non_dessinee; vu = []\n"
        "def relever(E, cles):\n"
        "    vu.append((E, set(cles))); return compter(E, cles)\n"
        "moteur.Moteur.encre_non_dessinee = relever\n"
        "sys.argv = ['outils/construire.py', 'sortie.html']\n"
        "runpy.run_path('outils/construire.py')\n"
        "E, cles = vu[-1]; peint = np.zeros_like(E.garde)\n"
        "for k in cles: peint |= E.M[k]\n"
        "print(json.dumps(np.argwhere(peint).tolist()))\n"
    )
    resultat = subprocess.run(
        [sys.executable, "-c", programme], cwd=dossier, capture_output=True, text=True, check=True
    )
    sortie, peint = resultat.stdout.splitlines()
    return {"sortie": sortie, "peint": {(y, x) for y, x in json.loads(peint)}}


def compteur(sortie: str) -> int:
    """Le nombre que `construire.py` affiche à la fin de la construction."""
    return int(sortie.rsplit("=", 1)[1])


def test_ca13_les_etapes_ne_peignent_que_de_l_encre(tmp_path: Path) -> None:
    """REQ-13 CA-13 : avec nuque, aucune étape ne peint un pixel blanc, rebouchage compris."""
    resultat = construire(tmp_path, [{"nom": "nuque", "points": [[100, 20], [100, 80]]}])
    assert resultat["peint"] <= pixels(RECTANGLE)


def test_ca14_le_moteur_affiche_0(tmp_path: Path) -> None:
    """REQ-14 CA-14 : avec nuque, toute l'encre est dessinée : le moteur affiche « 0 »."""
    resultat = construire(tmp_path, [{"nom": "nuque", "points": [[100, 20], [100, 80]]}])
    assert resultat["peint"] == pixels(RECTANGLE)
    assert compteur(resultat["sortie"]) == 0


def test_ca17_la_construction_affiche_0(tmp_path: Path) -> None:
    """REQ-17 REQ-14 CA-17 : avec la ligne x = 41, la colonne x = 40 est dessinée ; « 0 »."""
    resultat = construire(tmp_path, [{"nom": "x41", "points": [[41, 20], [41, 80]]}])
    assert pixels(bloc(40, 40, 30, 69)) <= resultat["peint"]
    assert compteur(resultat["sortie"]) == 0


def test_req14_compte_l_encre_qu_aucune_etape_ne_dessine(tmp_path: Path) -> None:
    """REQ-14 : le trait d'une partie absente de `sequence_croquis` n'est dessiné par aucune étape.

    Un trait de 60 px (y = 10, x = 120 à 179) dans vetement, que la séquence omet : le moteur
    affiche 60. L'aplat de vetement, lui, est dessiné à l'étape des aplats.
    """
    trait = bloc(120, 179, 10, 10)
    resultat = construire(
        tmp_path,
        [{"nom": "nuque", "points": [[100, 20], [100, 80]]}],
        encre=RECTANGLE | trait,
        sequence=("cheveux",),
    )
    assert resultat["peint"] == pixels(RECTANGLE)
    assert compteur(resultat["sortie"]) == 60
