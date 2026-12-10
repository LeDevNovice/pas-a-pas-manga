"""Tests de pas_a_pas.analyse : une analyse, son cadre, son échelle, ses lignes de séparation."""

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from PIL import Image

import pas_a_pas.analyse
import pas_a_pas.moteur
from pas_a_pas.analyse import AnalyseInvalide, Cadre, Element, Separation, echelle, lire_analyse


def cadre_json(**valeurs: Any) -> dict[str, Any]:
    cadre: dict[str, Any] = {
        "x0": 0,
        "y0": 0,
        "x1": 200,
        "y1": 100,
        "largeur_cm": 10,
        "hauteur_cm": 5,
        "feuille": "A4 paysage",
    }
    cadre.update(valeurs)
    return cadre


CARRE = [[[0, 0], [9, 0], [9, 9], [0, 9]]]


def analyse_v2(*elements: dict[str, Any], **champs: Any) -> dict[str, Any]:
    """Une analyse qui déclare des éléments (format v2, technical.md §4.7)."""
    return {"cadre": cadre_json(), "elements": list(elements), **champs}


def test_echelle_moyenne_des_deux_axes() -> None:
    """Échelle : pixels de la case par cm de feuille, moyenne des deux côtés du cadre.

    200 px pour 10 cm donnent 20 px/cm, 100 px pour 4 cm en donnent 25 : l'échelle vaut 22,5.
    """
    cadre = Cadre(x0=0, y0=0, x1=200, y1=100, largeur_cm=10, hauteur_cm=4)
    assert echelle(cadre) == 22.5


def test_lit_le_cadre() -> None:
    """Le cadre de l'analyse est lu avec ses coordonnées en pixels et sa taille en cm."""
    analyse = lire_analyse({"cadre": cadre_json(x0=12, y0=8, x1=212, y1=108)})
    assert analyse.cadre == Cadre(x0=12, y0=8, x1=212, y1=108, largeur_cm=10, hauteur_cm=5)


def test_separations_absentes() -> None:
    """Un champ `separations` absent veut dire aucune ligne de séparation (technical.md §4.1)."""
    assert lire_analyse({"cadre": cadre_json()}).separations == ()


def test_lit_les_separations() -> None:
    """Chaque ligne de séparation est lue, nom et points, dans l'ordre (technical.md §4.1)."""
    analyse = lire_analyse(
        {
            "cadre": cadre_json(),
            "separations": [
                {"nom": "nuque", "points": [[100, 20], [100, 80]]},
                {"nom": "epaule", "points": [[10, 5], [20, 15], [30, 5]]},
            ],
        }
    )
    assert analyse.separations == (
        Separation(nom="nuque", points=((100, 20), (100, 80))),
        Separation(nom="epaule", points=((10, 5), (20, 15), (30, 5))),
    )


@pytest.mark.parametrize("points", [[[100, 20]], []], ids=["un point", "aucun point"])
def test_separation_de_moins_de_deux_points_refusee(points: list[list[int]]) -> None:
    """REQ-15, CA-15 : une ligne de séparation de moins de deux points est refusée, nommée."""
    with pytest.raises(AnalyseInvalide, match="nuque"):
        lire_analyse(
            {
                "cadre": cadre_json(),
                "separations": [
                    {"nom": "epaule", "points": [[10, 5], [30, 5]]},
                    {"nom": "nuque", "points": points},
                ],
            }
        )


def test_moteur_refuse_une_separation_d_un_point(tmp_path: Path) -> None:
    """REQ-15, CA-15 : le moteur refuse l'analyse dont la ligne `nuque` n'a qu'un point.

    Lancé comme dans un dossier d'analyse : message sur la sortie d'erreur, code non nul, rien
    sur la sortie standard (technical.md §4.5).
    """
    outils = tmp_path / "outils"
    outils.mkdir()
    for source in Path(pas_a_pas.moteur.__file__).parent.glob("*.py"):
        if source.name != "__init__.py":
            shutil.copy(source, outils / source.name)
    for police in Path(pas_a_pas.moteur.__file__).parent.glob("DejaVuSans-Bold.*"):
        shutil.copy(police, outils / police.name)
    shutil.copy(pas_a_pas.analyse.__file__, outils / "analyse.py")
    case = np.full((100, 200), 255, np.uint8)
    Image.fromarray(case).save(tmp_path / "case.jpg", format="PNG")
    analyse = {
        "personnage": {"nom": "Test", "polygones": [[[0, 0], [199, 0], [199, 99], [0, 99]]]},
        "cadre": cadre_json(),
        "parties": [{"id": "tout", "polygones": [[[0, 0], [199, 0], [199, 99], [0, 99]]]}],
        "separations": [{"nom": "nuque", "points": [[100, 20]]}],
    }
    (tmp_path / "analyse.json").write_text(json.dumps(analyse), encoding="utf8")
    subprocess.run([sys.executable, "outils/couches.py"], cwd=tmp_path, check=True)

    resultat = subprocess.run(
        [sys.executable, "outils/verifier.py"], cwd=tmp_path, capture_output=True, text=True
    )

    assert resultat.returncode != 0
    assert "nuque" in resultat.stderr
    assert "Traceback" not in resultat.stderr
    assert resultat.stdout == ""


def test_req64_lit_les_elements_et_leurs_consignes() -> None:
    """technical.md §4.7, décision Q7 : chaque élément est lu, dans l'ordre, avec son id, son type,
    son titre et ses polygones ; `outil`, `texte` et `pourquoi` sont facultatifs."""
    analyse = lire_analyse(
        analyse_v2(
            {
                "id": "p2",
                "type": "personnage",
                "titre": "Le second personnage",
                "polygones": CARRE,
                "outil": "HB, léger",
                "texte": "<ul><li>Le dos</li></ul>",
                "pourquoi": "Il cache le décor.",
            },
            {"id": "b1", "type": "bulle", "titre": "La bulle du haut", "polygones": CARRE},
        )
    )
    carre = (((0, 0), (9, 0), (9, 9), (0, 9)),)
    assert analyse.elements == (
        Element(
            id="p2",
            type="personnage",
            titre="Le second personnage",
            polygones=carre,
            outil="HB, léger",
            texte="<ul><li>Le dos</li></ul>",
            pourquoi="Il cache le décor.",
        ),
        Element(id="b1", type="bulle", titre="La bulle du haut", polygones=carre),
    )


def test_lit_la_sequence_de_croquis_avec_les_elements() -> None:
    """technical.md §4.7, décision Q7 : les identifiants d'éléments entrent dans `sequence_croquis`
    comme les parties et les contrôles ; la séquence est lue dans l'ordre."""
    analyse = lire_analyse(
        analyse_v2(
            {"id": "b1", "type": "bulle", "titre": "La bulle", "polygones": CARRE},
            sequence_croquis=["oeil", "b1", "controle:c3", "nez"],
        )
    )
    assert analyse.sequence_croquis == ("oeil", "b1", "controle:c3", "nez")


def test_sans_elements_aucun_element() -> None:
    """technical.md §4.7 : une analyse sans `elements` se lit comme avant, sans élément."""
    analyse = lire_analyse({"cadre": cadre_json()})
    assert analyse.elements == ()
    assert analyse.sequence_croquis == ()


GRILLE_DE_0_ET_1 = [[0, 1, 1, 0], [1, 1, 1, 1], [0, 1, 1, 0]]
BULLE = {"id": "b1", "type": "bulle", "titre": "La bulle", "polygones": CARRE}


@pytest.mark.parametrize(
    "analyse",
    [
        analyse_v2({**BULLE, "masque": GRILLE_DE_0_ET_1}),
        analyse_v2(BULLE, masque=GRILLE_DE_0_ET_1),
        analyse_v2(BULLE, parties=[{"id": "oeil", "polygones": CARRE, "masque": GRILLE_DE_0_ET_1}]),
        analyse_v2(
            BULLE, tete={"cercles": [{"cx": 5, "cy": 5, "r": 3, "masque": GRILLE_DE_0_ET_1}]}
        ),
        analyse_v2(BULLE, preparation={"masque": GRILLE_DE_0_ET_1}),
        analyse_v2({**BULLE, "polygones": {"masque": GRILLE_DE_0_ET_1}}),
        analyse_v2(BULLE, a_omettre=[{"masque": GRILLE_DE_0_ET_1}]),
        analyse_v2(BULLE, tete=[{"masque": GRILLE_DE_0_ET_1}]),
    ],
    ids=[
        "dans un élément",
        "à la racine",
        "dans une partie",
        "dans un cercle de la tête",
        "sous un texte",
        "dans les polygones d'un élément",
        "dans une zone à omettre",
        "dans une tête en liste",
    ],
)
def test_ca64_un_champ_masque_est_refuse_et_nomme(analyse: dict[str, Any]) -> None:
    """CA-64 (REQ-64) : une analyse qui déclare des éléments et ajoute un champ `masque`, grille
    de 0 et de 1, est refusée par un message qui nomme `masque`, où qu'il soit dans l'analyse."""
    with pytest.raises(AnalyseInvalide, match="masque"):
        lire_analyse(analyse)


IMAGE = "data:image/png;base64,iVBORw0KGgo="


@pytest.mark.parametrize(
    "analyse",
    [
        analyse_v2({**BULLE, "texte": IMAGE}),
        analyse_v2(BULLE, preparation=IMAGE),
        analyse_v2(BULLE, controles={"c1": {"titre": "Contrôle", "mesures": [{"texte": IMAGE}]}}),
    ],
    ids=["texte d'un élément", "préparation", "mesure d'un contrôle"],
)
def test_ca64_une_chaine_data_est_refusee(analyse: dict[str, Any]) -> None:
    """CA-64 (REQ-64) : une chaîne qui commence par `data:` (une image) fait refuser l'analyse qui
    déclare des éléments, avec un message qui nomme `data:`."""
    with pytest.raises(AnalyseInvalide, match="data:"):
        lire_analyse(analyse)


def test_req64_sans_elements_l_analyse_se_lit_comme_avant() -> None:
    """REQ-64 ne vaut que pour une analyse qui déclare des éléments ; sans `elements`, une analyse
    se lit comme aujourd'hui (technical.md §4.7, ajout compatible)."""
    analyse = lire_analyse(
        {"cadre": cadre_json(), "masque": GRILLE_DE_0_ET_1, "preparation": IMAGE}
    )
    assert analyse.elements == ()


def test_req64_l_exemple_complet_avec_des_elements_est_accepte() -> None:
    """REQ-64 : tous les champs du format d'analyse sont connus ; l'analyse d'exemple, à laquelle on
    ajoute un élément de chacun des sept types placé dans `sequence_croquis`, se lit sans refus."""
    exemple = json.loads(
        (Path(__file__).parent / "donnees/exemple/analyse.json").read_text("utf-8")
    )
    types = ("personnage", "bulle", "texte", "onomatopee", "decor", "trame", "effet")
    elements = [
        {"id": f"e{i}", "type": t, "titre": t, "polygones": CARRE, "outil": "HB", "pourquoi": "…"}
        for i, t in enumerate(types)
    ]
    sequence = [*exemple["sequence_croquis"], *(e["id"] for e in elements)]
    analyse = lire_analyse({**exemple, "elements": elements, "sequence_croquis": sequence})
    assert tuple(e.type for e in analyse.elements) == types


def test_un_type_d_element_hors_des_sept_est_refuse() -> None:
    """technical.md §4.7 : `type` est l'un des sept types ; un autre type est refusé et nommé."""
    with pytest.raises(AnalyseInvalide, match="vehicule"):
        lire_analyse(analyse_v2({**BULLE, "type": "vehicule"}))


@pytest.mark.parametrize("champ", ["id", "type", "titre", "polygones"])
def test_un_element_sans_champ_obligatoire_est_refuse(champ: str) -> None:
    """technical.md §4.7 : id, type, titre et polygones sont obligatoires ; seuls `outil`, `texte`
    et `pourquoi` sont facultatifs. L'absence est refusée par un message qui nomme le champ."""
    element = {k: v for k, v in BULLE.items() if k != champ}
    with pytest.raises(AnalyseInvalide, match=f"« {champ} »"):
        lire_analyse(analyse_v2(element))
