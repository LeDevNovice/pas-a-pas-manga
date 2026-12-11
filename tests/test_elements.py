"""Les éléments de la case, chacun dessiné dans sa propre étape (M4.3 ; technical.md §4.7).

Case de test entière de product.md §4 (appétit 2) : case blanche de 300 × 200 px, cadre
(0, 0, 300, 200) ; personnage principal d'une seule partie `p1`, rectangle noir plein x = 40 à 99,
y = 60 à 159 (6 000 px) ; éléments, dans l'ordre de `elements` : texte `t1`, segment y = 30,
x = 130 à 169 (40 px) ; bulle `b1`, contour d'un pixel du rectangle x = 120 à 179, y = 10 à 49
(196 px) ; autre personnage `p2`, rectangle noir plein x = 200 à 239, y = 80 à 159 (3 200 px) ;
trame `tr1`, points isolés aux x multiples de 4 de 0 à 296 et y = 184, 188, 192, 196 (300 px).
Encre : 9 736 px. Chaque zone est un rectangle grossier qui englobe son élément ; `t1`, déclaré
avant `b1`, prend ses 40 px. Séquence : `p1, b1, t1, p2, tr1`.

Le cœur `composer_pas_a_pas` tourne comme dans un dossier d'analyse (import à plat des outils) ;
chaque étape rend `dessin`, les pixels de la case qu'elle dessine (en rouge, l'étape en cours).
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import cv2
import numpy as np
import numpy.typing as npt
import pytest
from PIL import Image

import pas_a_pas.analyse
import pas_a_pas.moteur

Masque = npt.NDArray[np.bool_]
Pixels = set[tuple[int, int]]

LARGEUR, HAUTEUR = 300, 200


def bloc(x0: int, x1: int, y0: int, y1: int) -> Masque:
    """Les pixels de x0 à x1 et de y0 à y1, bornes comprises."""
    masque = np.zeros((HAUTEUR, LARGEUR), bool)
    masque[y0 : y1 + 1, x0 : x1 + 1] = True
    return masque


def pixels(masque: Masque) -> Pixels:
    return {(int(y), int(x)) for y, x in np.argwhere(masque)}


P1 = bloc(40, 99, 60, 159)
P2 = bloc(200, 239, 80, 159)
B1 = bloc(120, 179, 10, 49) & ~bloc(121, 178, 11, 48)
T1 = bloc(130, 169, 30, 30)
TR1 = np.zeros((HAUTEUR, LARGEUR), bool)
TR1[184:197:4, 0:297:4] = True
ENCRE = P1 | P2 | B1 | T1 | TR1


def rect(x0: int, y0: int, x1: int, y1: int) -> list[list[int]]:
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def element(id_: str, type_: str, titre: str, zone: list[list[int]]) -> dict[str, Any]:
    return {"id": id_, "type": type_, "titre": titre, "polygones": [zone]}


def analyse_entiere() -> dict[str, Any]:
    """L'analyse de la case de test entière."""
    return {
        "personnage": {"nom": "Test", "polygones": [rect(35, 55, 104, 164)]},
        "cadre": {
            "x0": 0,
            "y0": 0,
            "x1": 300,
            "y1": 200,
            "largeur_cm": 15,
            "hauteur_cm": 10,
            "feuille": "A4 paysage",
        },
        "masses": [{"nom": "bloc", "polygone": rect(40, 60, 99, 159)}],
        "reperes": [{"id": "A", "nom": "coin", "x": 40, "y": 60}],
        "tete": {"cercles": [{"cx": 70, "cy": 80, "r": 15}]},
        "corps": {"lignes": [{"nom": "ligne", "points": [[70, 100], [70, 159]]}]},
        "parties": [
            {
                "id": "p1",
                "titre": "Le corps",
                "groupe": "corps",
                "polygones": [rect(35, 55, 104, 164)],
            }
        ],
        "elements": [
            element("t1", "texte", "Le texte de la bulle", rect(125, 25, 174, 35)),
            element("b1", "bulle", "La bulle du haut", rect(115, 5, 184, 54)),
            element("p2", "personnage", "Le second personnage", rect(195, 75, 244, 164)),
            element("tr1", "trame", "La trame du bas", rect(0, 180, 299, 199)),
        ],
        "sequence_croquis": ["p1", "b1", "t1", "p2", "tr1"],
    }


def lancer(dossier: Path, analyse: dict[str, Any]) -> subprocess.CompletedProcess[str]:
    """Lance `composer_pas_a_pas` sur la case de test dans `dossier` ; la sortie est le JSON des
    étapes (titre et pixels dessinés, dans l'ordre) et de l'encre non dessinée."""
    outils = dossier / "outils"
    outils.mkdir()
    source = Path(pas_a_pas.moteur.__file__).parent
    for fichier in source.glob("*.py"):
        if fichier.name != "__init__.py":
            shutil.copy(fichier, outils / fichier.name)
    for police in source.glob("DejaVuSans-Bold.*"):
        shutil.copy(police, outils / police.name)
    shutil.copy(pas_a_pas.analyse.__file__, outils / "analyse.py")
    # Contenu PNG sous le nom attendu par les outils : sans perte, les comptes restent exacts.
    Image.fromarray(np.where(ENCRE, 0, 255).astype(np.uint8)).save(
        dossier / "case.jpg", format="PNG"
    )
    programme = (
        "import json, sys\n"
        "sys.path.insert(0, 'outils')\n"
        "import numpy as np\n"
        "from PIL import Image\n"
        "from composer import composer_pas_a_pas\n"
        "case = np.asarray(Image.open('case.jpg').convert('RGB'))\n"
        "p = composer_pas_a_pas(case, json.loads(sys.argv[1]))\n"
        "print(json.dumps({'etapes': [[e.titre, np.argwhere(e.dessin).tolist()] for e in p.etapes],"
        " 'consignes': [[e.titre, e.outil, e.texte] for e in p.etapes],"
        " 'encre_non_dessinee': p.encre_non_dessinee}))\n"
    )
    return subprocess.run(
        [sys.executable, "-c", programme, json.dumps(analyse)],
        cwd=dossier,
        capture_output=True,
        text=True,
    )


def construire(dossier: Path, analyse: dict[str, Any]) -> dict[str, Any]:
    resultat = lancer(dossier, analyse)
    assert resultat.returncode == 0, resultat.stderr
    sortie: dict[str, Any] = json.loads(resultat.stdout)
    return sortie


def composer(dossier: Path, analyse: dict[str, Any]) -> list[tuple[str, Pixels]]:
    """Les étapes du pas-à-pas de la case : titre et pixels dessinés, dans l'ordre."""
    etapes = construire(dossier, analyse)["etapes"]
    return [(titre, {(y, x) for y, x in dessin}) for titre, dessin in etapes]


def encre_non_dessinee(dossier: Path, analyse: dict[str, Any]) -> int:
    """Le décompte final du pas-à-pas : l'encre qu'aucune étape ne dessine."""
    nombre: int = construire(dossier, analyse)["encre_non_dessinee"]
    return nombre


def sans_tr1() -> dict[str, Any]:
    """L'analyse entière d'où la trame `tr1` est retirée, des éléments comme de la séquence."""
    analyse = analyse_entiere()
    analyse["elements"] = [e for e in analyse["elements"] if e["id"] != "tr1"]
    analyse["sequence_croquis"].remove("tr1")
    return analyse


def consignes(dossier: Path, analyse: dict[str, Any]) -> dict[str, tuple[str, str]]:
    """L'outil et le texte de chaque étape, par titre."""
    return {titre: (o, t) for titre, o, t in construire(dossier, analyse)["consignes"]}


def etape(etapes: list[tuple[str, Pixels]], titre: str) -> Pixels:
    """Les pixels que dessine l'unique étape de ce titre."""
    trouvees = [dessin for t, dessin in etapes if t == titre]
    assert len(trouvees) == 1, [t for t, _ in etapes]
    return trouvees[0]


def titres(etapes: list[tuple[str, Pixels]]) -> list[str]:
    return [t for t, _ in etapes]


def test_ca62_la_bulle_a_son_etape_qui_dessine_ses_196_px(tmp_path: Path) -> None:
    """REQ-62 CA-62 : une étape a le titre « La bulle du haut » et dessine les 196 px de b1."""
    etapes = composer(tmp_path, analyse_entiere())
    assert len(pixels(B1)) == 196
    assert etape(etapes, "La bulle du haut") == pixels(B1)


def test_le_texte_declare_avant_sa_bulle_garde_ses_40_px(tmp_path: Path) -> None:
    """REQ-62 (technical.md §4.7, chevauchement) : la zone de t1 est dans celle de b1 ; t1, déclaré
    avant, prend ses 40 px, et l'étape de la bulle ne les dessine pas."""
    etapes = composer(tmp_path, analyse_entiere())
    assert etape(etapes, "Le texte de la bulle") == pixels(T1)
    assert not etape(etapes, "La bulle du haut") & pixels(T1)


FINITION = "Repasser et noircir : "


def test_ca148_une_finition_par_element_apres_les_aplats_dans_l_ordre(tmp_path: Path) -> None:
    """REQ-148 CA-148 REQ-62 : les étapes « Repasser et noircir » de b1, t1 et p2 suivent les
    aplats du personnage, dans cet ordre (celui de la séquence, pas celui de `elements`), et portent
    leurs titres ; tr1, faite de points, n'en a pas ; aucune étape ne s'appelle « … : le reste de la
    case »."""
    ordre = titres(composer(tmp_path, analyse_entiere()))
    corps = ordre.index("Les aplats : le corps")
    assert ordre[corps + 1 : corps + 4] == [
        FINITION + "La bulle du haut",
        FINITION + "Le texte de la bulle",
        FINITION + "Le second personnage",
    ]
    assert [t for t in ordre if t.startswith(FINITION)] == ordre[corps + 1 : corps + 4]
    assert not [t for t in ordre if t.endswith("le reste de la case")]


def test_ca148_chaque_finition_dessine_le_trait_puis_les_aplats_de_son_element(
    tmp_path: Path,
) -> None:
    """REQ-148 CA-148 REQ-62 : la finition de p2, une étape qui le nomme, dessine ses 3 200 px (le
    bord de l'aplat et son intérieur) ; celles de b1 et t1, leurs 196 et 40 px."""
    etapes = composer(tmp_path, analyse_entiere())
    assert len(pixels(P2)) == 3200
    assert etape(etapes, FINITION + "Le second personnage") == pixels(P2)
    assert etape(etapes, FINITION + "La bulle du haut") == pixels(B1)
    assert etape(etapes, FINITION + "Le texte de la bulle") == pixels(T1)


def test_la_trame_a_son_croquis_puis_ses_petits_traits_vont_aux_hachures(tmp_path: Path) -> None:
    """REQ-62 (décision Q7, précisée le 2026-12-10) : l'étape de croquis de tr1 dessine ses 300 px,
    petits traits compris ; ses petits traits sont repassés dans « Les hachures »."""
    etapes = composer(tmp_path, analyse_entiere())
    assert etape(etapes, "La trame du bas") == pixels(TR1)
    hachures = etape(etapes, "Les hachures")
    assert hachures == pixels(TR1)


def test_ca60_chacun_des_9736_px_est_dessine_sans_pixel_ajoute(tmp_path: Path) -> None:
    """REQ-60 REQ-13 CA-60 : les 9 736 px d'encre sont dessinés dans au moins une étape, et aucune
    étape ne dessine un pixel blanc."""
    etapes = composer(tmp_path, analyse_entiere())
    dessine = set().union(*(dessin for _, dessin in etapes))
    assert len(pixels(ENCRE)) == 9736
    assert dessine == pixels(ENCRE)


def test_le_personnage_principal_passe_avant_les_elements(tmp_path: Path) -> None:
    """REQ-62 (technical.md §4.7, chevauchement) : une zone de trame qui couvre toute la case ne
    prend ni l'encre du personnage, ni celle des éléments déclarés avant elle."""
    analyse = analyse_entiere()
    analyse["elements"][3]["polygones"] = [rect(0, 0, 299, 199)]
    etapes = composer(tmp_path, analyse)
    assert etape(etapes, "La trame du bas") == pixels(TR1)


def test_l_encre_hors_du_cadre_n_est_pas_dessinee(tmp_path: Path) -> None:
    """REQ-60 : seule l'encre dans le cadre compte ; avec le cadre (0, 0, 240, 160), la trame, en
    dessous, n'est dessinée dans aucune étape."""
    analyse = analyse_entiere()
    analyse["cadre"].update({"x1": 240, "y1": 160})
    etapes = composer(tmp_path, analyse)
    dessine = set().union(*(dessin for _, dessin in etapes))
    assert dessine == pixels(ENCRE & ~TR1)


TITRES = {
    "p1": "Le corps",
    "b1": "La bulle du haut",
    "t1": "Le texte de la bulle",
    "p2": "Le second personnage",
    "tr1": "La trame du bas",
}


def test_ca63_les_etapes_suivent_la_sequence_declaree(tmp_path: Path) -> None:
    """REQ-63 CA-63 : avec la séquence `p1, b1, t1, p2, tr1`, les étapes de ces éléments
    apparaissent dans cet ordre ; l'étape de b1 dessine 196 px et celle de t1 40 px."""
    etapes = composer(tmp_path, analyse_entiere())
    ordre = [t for t in titres(etapes) if t in TITRES.values()]
    assert ordre == [TITRES[k] for k in ("p1", "b1", "t1", "p2", "tr1")]
    assert len(etape(etapes, "La bulle du haut")) == 196
    assert len(etape(etapes, "Le texte de la bulle")) == 40


def test_ca63_la_sequence_inverse_donne_l_ordre_inverse(tmp_path: Path) -> None:
    """REQ-63 CA-63 : avec la séquence `tr1, p2, t1, b1, p1`, les étapes viennent dans l'ordre
    inverse ; b1 dessine toujours 196 px et t1 40 px (la priorité suit `elements`, pas la
    séquence)."""
    analyse = analyse_entiere()
    analyse["sequence_croquis"] = ["tr1", "p2", "t1", "b1", "p1"]
    etapes = composer(tmp_path, analyse)
    ordre = [t for t in titres(etapes) if t in TITRES.values()]
    assert ordre == [TITRES[k] for k in ("tr1", "p2", "t1", "b1", "p1")]
    assert etape(etapes, "La bulle du haut") == pixels(B1)
    assert etape(etapes, "Le texte de la bulle") == pixels(T1)


def test_ca63_un_element_absent_de_la_sequence_fait_refuser_l_analyse(tmp_path: Path) -> None:
    """REQ-63 CA-63 : avec la séquence `p1, b1, t1, p2`, où tr1 manque, le moteur refuse
    l'analyse avec un message qui nomme `tr1`."""
    analyse = analyse_entiere()
    analyse["sequence_croquis"] = ["p1", "b1", "t1", "p2"]
    resultat = lancer(tmp_path, analyse)
    assert resultat.returncode != 0
    assert "AnalyseInvalide" in resultat.stderr
    assert "tr1" in resultat.stderr.strip().splitlines()[-1]


def test_ca61_toute_l_encre_est_dessinee_le_decompte_vaut_0(tmp_path: Path) -> None:
    """REQ-61 CA-61 : pour la case de test entière, le moteur affiche « 0 »."""
    assert encre_non_dessinee(tmp_path, analyse_entiere()) == 0


def test_ca61_sans_la_trame_le_decompte_vaut_300(tmp_path: Path) -> None:
    """REQ-61 CA-61 : avec une analyse d'où la trame tr1 est retirée, le moteur affiche « 300 » :
    l'encre hors du personnage compte, pas seulement celle du personnage."""
    assert len(pixels(TR1)) == 300
    assert encre_non_dessinee(tmp_path, sans_tr1()) == 300


def test_req61_a_omettre_ne_retire_plus_d_encre_du_decompte(tmp_path: Path) -> None:
    """REQ-61 (technical.md §4.7) : avec `elements`, une zone `a_omettre` qui couvre le personnage
    ne retire plus son encre du décompte : ses 6 000 px, dessinés par aucune étape, comptent."""
    analyse = analyse_entiere()
    analyse["a_omettre"] = [rect(35, 55, 104, 164)]
    assert encre_non_dessinee(tmp_path, analyse) == 6000


def test_req61_l_encre_hors_du_cadre_ne_compte_pas(tmp_path: Path) -> None:
    """REQ-61 : le décompte porte sur l'encre dans le cadre ; avec le cadre (0, 0, 240, 160) et
    sans tr1, la trame, en dessous du cadre, ne compte pas."""
    analyse = sans_tr1()
    analyse["cadre"].update({"x1": 240, "y1": 160})
    assert encre_non_dessinee(tmp_path, analyse) == 0


def p2_en_parties(
    haut: list[list[int]], bas: list[list[int]], sequence: list[str]
) -> dict[str, Any]:
    """L'analyse entière où `p2` déclare deux parties, `p2h` (zone `haut`) et `p2b` (zone `bas`),
    avec la séquence donnée."""
    analyse = analyse_entiere()
    analyse["elements"][2]["parties"] = [
        {"id": "p2h", "titre": "Le haut du second personnage", "polygones": [haut]},
        {"id": "p2b", "titre": "Le bas du second personnage", "polygones": [bas]},
    ]
    analyse["sequence_croquis"] = sequence
    return analyse


SEQUENCE_EN_PARTIES = ["p1", "b1", "t1", "p2h", "p2b", "tr1"]


def test_ca147_une_etape_par_partie_dans_l_ordre_qui_reunissent_le_croquis_de_p2(
    tmp_path: Path,
) -> None:
    """REQ-147 CA-147 : avec `p2h` (y = 75 à 119) et `p2b` (y = 120 à 164), deux étapes portent
    leurs titres, dans cet ordre, aucune n'est vide, et leurs pixels réunis sont ceux de l'étape de
    croquis de `p2` sans parties."""
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    sans_parties = etape(composer(tmp_path / "a", analyse_entiere()), "Le second personnage")
    analyse = p2_en_parties(rect(195, 75, 244, 119), rect(195, 120, 244, 164), SEQUENCE_EN_PARTIES)
    etapes = composer(tmp_path / "b", analyse)
    ordre = titres(etapes)
    haut = etape(etapes, "Le haut du second personnage")
    bas = etape(etapes, "Le bas du second personnage")
    assert ordre.index("Le haut du second personnage") + 1 == ordre.index(
        "Le bas du second personnage"
    )
    assert "Le second personnage" not in ordre
    assert haut and bas
    assert haut | bas == sans_parties
    assert haut == {(y, x) for y, x in sans_parties if y <= 119}


def test_req147_l_encre_hors_des_zones_des_parties_va_a_la_plus_proche(tmp_path: Path) -> None:
    """REQ-147 (technical.md §4.7) : l'encre de l'élément qui n'est dans la zone d'aucune de ses
    parties va à la plus proche ; ici `p2h` (y = 75 à 99) et `p2b` (y = 140 à 164) laissent y = 100
    à 139 hors de toute zone."""
    analyse = p2_en_parties(rect(195, 75, 244, 99), rect(195, 140, 244, 164), SEQUENCE_EN_PARTIES)
    etapes = composer(tmp_path, analyse)
    haut = etape(etapes, "Le haut du second personnage")
    bas = etape(etapes, "Le bas du second personnage")
    assert (110, 200) in haut and (110, 200) not in bas
    assert (130, 200) in bas and (130, 200) not in haut


def test_req147_une_encre_dans_deux_zones_va_a_la_premiere_partie(tmp_path: Path) -> None:
    """REQ-147 (technical.md §4.7) : l'encre dans les zones de deux parties va à la première
    déclarée ; ici `p2h` (y = 75 à 139) recouvre `p2b` (y = 120 à 164) de y = 120 à 139."""
    analyse = p2_en_parties(rect(195, 75, 244, 139), rect(195, 120, 244, 164), SEQUENCE_EN_PARTIES)
    etapes = composer(tmp_path, analyse)
    assert (130, 200) in etape(etapes, "Le haut du second personnage")
    assert (130, 200) not in etape(etapes, "Le bas du second personnage")


def test_req147_avec_des_parties_toute_l_encre_est_dessinee(tmp_path: Path) -> None:
    """REQ-147 REQ-60 REQ-61 : avec les parties de CA-147, les 9 736 px restent dessinés, aucun
    pixel n'est ajouté, et le décompte vaut 0."""
    analyse = p2_en_parties(rect(195, 75, 244, 119), rect(195, 120, 244, 164), SEQUENCE_EN_PARTIES)
    sortie = construire(tmp_path, analyse)
    dessine = {(y, x) for _, dessin in sortie["etapes"] for y, x in dessin}
    assert dessine == pixels(ENCRE)
    assert sortie["encre_non_dessinee"] == 0


def test_req147_l_aplat_d_un_element_en_parties_reste_apres_le_personnage(tmp_path: Path) -> None:
    """REQ-147 REQ-148 (technical.md §4.7 : la finition reste une étape par élément) : avec les
    parties de CA-147, p2 a une seule finition, après les aplats du personnage, qui repasse le trait
    de ses deux parties et remplit son aplat : ses 3 200 px."""
    analyse = p2_en_parties(rect(195, 75, 244, 119), rect(195, 120, 244, 164), SEQUENCE_EN_PARTIES)
    etapes = composer(tmp_path, analyse)
    ordre = titres(etapes)
    assert ordre[ordre.index("Les aplats : le corps") + 3] == FINITION + "Le second personnage"
    assert etape(etapes, FINITION + "Le second personnage") == pixels(P2)
    assert etape(etapes, "Les aplats : le corps") == pixels(P1)


@pytest.mark.parametrize(
    ("sequence", "nom"),
    [(["p1", "b1", "t1", "p2h", "tr1"], "p2b"), (["p1", "b1", "t1", "p2", "tr1"], "p2")],
)
def test_ca147_le_moteur_refuse_une_sequence_fausse_et_nomme(
    tmp_path: Path, sequence: list[str], nom: str
) -> None:
    """REQ-147 CA-147 : avec `p1, b1, t1, p2h, tr1`, le moteur refuse l'analyse par un message qui
    nomme `p2b` ; avec `p1, b1, t1, p2, tr1`, par un message qui nomme `p2`."""
    analyse = p2_en_parties(rect(195, 75, 244, 119), rect(195, 120, 244, 164), sequence)
    resultat = lancer(tmp_path, analyse)
    assert resultat.returncode != 0
    assert "AnalyseInvalide" in resultat.stderr
    assert f"« {nom} »" in resultat.stderr.strip().splitlines()[-1]


def case_grise() -> tuple[npt.NDArray[np.uint8], Masque, Masque]:
    """La case de CA-145 : 300 × 200 px de papier gris à 200, un trait d'un pixel à 150 de x = 20 à
    279, y = 100, et un aplat à 40 de x = 20 à 39, y = 20 à 39 ; rend la case, le trait et
    l'aplat."""
    trait, aplat = bloc(20, 279, 100, 100), bloc(20, 39, 20, 39)
    case = np.full((HAUTEUR, LARGEUR), 200, np.uint8)
    case[trait], case[aplat] = 150, 40
    return case, trait, aplat


def test_ca145_le_trait_clair_sur_papier_gris_est_de_l_encre() -> None:
    """REQ-145 CA-145 : sur le papier gris à 200, l'encre compte les 260 px du trait à 150 et les
    400 px de l'aplat à 40, et aucun pixel du papier."""
    from pas_a_pas.moteur.couches import calculer_couches

    case, trait, aplat = case_grise()
    encre = calculer_couches(case)["ink"].astype(bool)
    assert len(pixels(trait)) == 260 and len(pixels(aplat)) == 400
    assert pixels(encre) == pixels(trait | aplat)


def test_req145_un_trait_de_40_niveaux_sous_le_papier_n_est_pas_de_l_encre() -> None:
    """REQ-145 : « plus sombre de plus de 40 niveaux » ; sur le papier à 200, le trait à 160 n'est
    pas de l'encre, le trait à 159 en est."""
    from pas_a_pas.moteur.couches import calculer_couches

    case, trait, aplat = case_grise()
    case[trait] = 160
    assert pixels(calculer_couches(case)["ink"].astype(bool)) == pixels(aplat)
    case[trait] = 159
    assert pixels(calculer_couches(case)["ink"].astype(bool)) == pixels(trait | aplat)


def test_ca145_la_case_de_test_entiere_garde_ses_9736_px() -> None:
    """REQ-145 CA-145 : la case de test entière, noir sur blanc, garde ses 9 736 px d'encre."""
    from pas_a_pas.moteur.couches import calculer_couches

    case = np.where(ENCRE, 0, 255).astype(np.uint8)
    assert pixels(calculer_couches(case)["ink"].astype(bool)) == pixels(ENCRE)


def image_etape(
    dossier: Path, case: npt.NDArray[np.uint8], analyse: dict[str, Any], titre: str
) -> Any:
    """L'image RGB de l'unique étape de ce titre, composée pour `case` (niveaux de gris)."""
    outils = dossier / "outils"
    outils.mkdir(exist_ok=True)
    source = Path(pas_a_pas.moteur.__file__).parent
    for fichier in source.glob("*.py"):
        if fichier.name != "__init__.py":
            shutil.copy(fichier, outils / fichier.name)
    for police in source.glob("DejaVuSans-Bold.*"):
        shutil.copy(police, outils / police.name)
    shutil.copy(pas_a_pas.analyse.__file__, outils / "analyse.py")
    Image.fromarray(case).save(dossier / "case.png")
    programme = (
        "import json, sys\n"
        "sys.path.insert(0, 'outils')\n"
        "import numpy as np\n"
        "from PIL import Image\n"
        "from composer import composer_pas_a_pas\n"
        "case = np.asarray(Image.open('case.png').convert('RGB'))\n"
        "p = composer_pas_a_pas(case, json.loads(sys.argv[1]))\n"
        "[e] = [e for e in p.etapes if e.titre == sys.argv[2]]\n"
        "e.image.save('etape.png')\n"
    )
    resultat = subprocess.run(
        [sys.executable, "-c", programme, json.dumps(analyse), titre],
        cwd=dossier,
        capture_output=True,
        text=True,
    )
    assert resultat.returncode == 0, resultat.stderr
    return np.asarray(Image.open(dossier / "etape.png").convert("RGB")).astype(int)


def feuille(
    dossier: Path,
    case: npt.NDArray[np.uint8],
    analyse: dict[str, Any],
    titre: str = "Gommer et contrôle final",
) -> Any:
    """La feuille de l'étape de ce titre, en gris, ramenée à la taille de la case.

    Le panneau « Sur ta feuille » de l'image d'étape est la feuille agrandie à 760 px de large
    (`compose`) : on lit chaque pixel de la case au centre de son agrandissement.
    """
    image = image_etape(dossier, case, analyse, titre)
    gris = np.asarray(Image.fromarray(image.astype(np.uint8)).convert("L")).astype(int)
    largeur = 760
    hauteur = int(HAUTEUR * largeur / LARGEUR)
    xs = 20 + largeur + 20 + ((np.arange(LARGEUR) + 0.5) * largeur / LARGEUR).astype(int)
    ys = 45 + ((np.arange(HAUTEUR) + 0.5) * hauteur / HAUTEUR).astype(int)
    return gris[np.ix_(ys, xs)]


def analyse_grise() -> dict[str, Any]:
    """Une analyse de la case de CA-145 sans éléments : une partie `p1` couvre le trait et
    l'aplat."""
    analyse = analyse_entiere()
    zone = rect(10, 10, 289, 110)
    analyse["personnage"]["polygones"] = [zone]
    analyse["parties"][0]["polygones"] = [zone]
    analyse["elements"], analyse["sequence_croquis"] = [], ["p1"]
    return analyse


def test_ca146_la_feuille_garde_la_noirceur_du_modele(tmp_path: Path) -> None:
    """REQ-146 CA-146 : à « Gommer et contrôle final », sur la feuille, chaque pixel de l'aplat à 40
    est plus sombre que chaque pixel du trait à 150, chaque pixel du trait est plus sombre que le
    blanc, et tout pixel hors de l'encre est blanc."""
    case, trait, aplat = case_grise()
    sheet = feuille(tmp_path, case, analyse_grise())
    # Le rééchantillonnage de l'agrandissement déborde de 3 px de la case autour d'un tracé ; la
    # feuille finale garde le cadre et ses tiers (x = 100 et 200, y = 67 et 133), qui ne sont pas
    # de l'encre mais la construction de l'étape « Le cadre et les tiers ».
    cadre = bloc(0, 299, 0, 199) & ~bloc(3, 296, 3, 196)
    tiers = bloc(97, 103, 0, 199) | bloc(197, 203, 0, 199) | bloc(0, 299, 64, 70)
    tiers |= bloc(0, 299, 130, 136)
    pres = cv2.dilate((trait | aplat).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    loin = ~pres & ~cadre & ~tiers
    assert sheet[aplat].max() < sheet[trait].min()
    assert sheet[trait].max() < 255
    assert sheet[loin].min() == 255


def test_req146_un_aplat_plus_large_que_le_fond_local_reste_sombre(tmp_path: Path) -> None:
    """REQ-146 : un aplat à 60 de 80 × 80 px, plus large que le disque du fond local, garde la
    noirceur du modèle sur la feuille finale : α = (200 − 60) / (200 − 40) = 0,875, soit un gris
    de 32 ; le fond local seul, sombre au cœur de l'aplat, le peindrait pâle."""
    case, _, _ = case_grise()
    case[bloc(200, 279, 10, 89)] = 60
    sheet = feuille(tmp_path, case, analyse_grise())
    interieur = bloc(205, 274, 15, 60)  # au-dessus du tiers y = 67, tracé par-dessus
    assert sheet[interieur].max() < 40


def test_req146_un_trait_pale_sur_un_papier_plus_clair_reste_visible(tmp_path: Path) -> None:
    """REQ-146 : sur un papier à 250 au tiers droit de la case (le papier médian reste à 200), un
    trait à 205, de l'encre pour REQ-145, est peint sur la feuille finale ; mesurée au papier médian
    seul, sa noirceur serait nulle et il resterait blanc."""
    case, _, _ = case_grise()
    case[bloc(200, 299, 0, 199)] = 250
    pale = bloc(230, 279, 105, 105)
    case[pale] = 205
    sheet = feuille(tmp_path, case, analyse_grise())
    assert sheet[pale].max() < 230


def test_req146_le_zoom_peint_le_trait_clair_avec_sa_noirceur(tmp_path: Path) -> None:
    """REQ-146 : dans le zoom de l'étape de croquis de `p1`, le trait à 150 sur le papier à 200
    n'est pas peint en rouge plein (225, 40, 25) mais en rouge pâle, à l'opacité du modèle."""
    case, _, _ = case_grise()
    image = image_etape(tmp_path, case, analyse_grise(), "Le corps")
    largeur = 760
    hauteur = int(HAUTEUR * largeur / LARGEUR)
    haut_zoom = 45 + hauteur + 40
    # Le zoom est centré sur le trait (x = 20 à 279) : sa colonne du milieu le traverse.
    colonne = image[haut_zoom : haut_zoom + 500, 20 + 380 - 2 : 20 + 380 + 3]
    rougeur = colonne[..., 0] - colonne[..., 1]
    assert 20 < rougeur.max() < 100


@pytest.mark.parametrize(
    "titre",
    # Le croquis de `p1` en rouge (étape en cours), puis en gris sous le trait de la tête.
    ["Le corps", "Repasser le trait : la tête"],
)
def test_req146_le_croquis_peint_le_trait_clair_avec_sa_noirceur(
    tmp_path: Path, titre: str
) -> None:
    """REQ-146 : sur la feuille, le trait à 150 sur le papier à 200 est peint à l'opacité du modèle,
    α = 0,3125 : son gris reste au-dessus de 150, quand la couleur pleine de l'étape (rouge ou gris
    du croquis) donne un gris de 95."""
    case, trait, _ = case_grise()
    sheet = feuille(tmp_path, case, analyse_grise(), titre)
    assert 150 < sheet[trait].min() and sheet[trait].max() < 255


# La consigne par défaut de chaque type d'élément (REQ-149), recopiée de technical.md §4.7.
CONSIGNES_DU_TABLEAU = {
    "personnage": (
        "HB, léger",
        "<ul><li>Le contour d'abord, d'un trait léger, puis les lignes intérieures.</li></ul>",
    ),
    "bulle": (
        "HB, léger",
        "<ul><li>Trace le contour d'un seul geste souple, puis ferme-le.</li>"
        "<li>La pointe va vers celui qui parle.</li></ul>",
    ),
    "texte": (
        "HB, léger",
        "<ul><li>Trace deux lignes guides très légères pour chaque ligne de texte, à la hauteur"
        " des lettres.</li><li>Écris d'abord le squelette de chaque lettre, puis épaissis-la.</li>"
        "</ul>",
    ),
    "onomatopee": (
        "HB, léger",
        "<ul><li>Pose le squelette de chaque lettre d'un trait, puis dessine son épaisseur"
        " autour.</li></ul>",
    ),
    "decor": ("HB, léger", "<ul><li>Les grandes lignes d'abord, les détails ensuite.</li></ul>"),
    "trame": (
        "HB, mine couchée",
        "<ul><li>Ne dessine pas les points un par un : ombre la zone d'un gris léger et régulier,"
        " mine couchée.</li><li>Garde une limite nette avec le blanc.</li></ul>",
    ),
    "effet": (
        "HB puis B",
        "<ul><li>Chaque trait d'un seul geste rapide, du départ vers la pointe, en relâchant la"
        " pression.</li></ul>",
    ),
}


def test_ca149_la_trame_sans_consigne_affiche_celle_de_son_type(tmp_path: Path) -> None:
    """REQ-149 CA-149 : `tr1` n'a ni outil ni texte ; son étape affiche « HB, mine couchée » et un
    texte qui commence par « Ne dessine pas les points un par un »."""
    outil, texte = consignes(tmp_path, analyse_entiere())["La trame du bas"]
    assert outil == "HB, mine couchée"
    assert texte.startswith("<ul><li>Ne dessine pas les points un par un")


def test_ca149_un_texte_declare_remplace_seulement_le_texte(tmp_path: Path) -> None:
    """REQ-149 CA-149 : avec un `texte` déclaré, c'est ce texte qui s'affiche ; l'outil, non
    déclaré, reste celui du type."""
    analyse = analyse_entiere()
    analyse["elements"][3]["texte"] = "<ul><li>Hachure la zone.</li></ul>"
    assert consignes(tmp_path, analyse)["La trame du bas"] == (
        "HB, mine couchée",
        "<ul><li>Hachure la zone.</li></ul>",
    )


def test_req149_un_outil_declare_remplace_seulement_l_outil(tmp_path: Path) -> None:
    """REQ-149 : un `outil` déclaré s'affiche ; le texte, non déclaré, reste celui du type."""
    analyse = analyse_entiere()
    analyse["elements"][3]["outil"] = "2B"
    assert consignes(tmp_path, analyse)["La trame du bas"] == (
        "2B",
        CONSIGNES_DU_TABLEAU["trame"][1],
    )


@pytest.mark.parametrize("type_", list(CONSIGNES_DU_TABLEAU))
def test_req149_chaque_type_a_l_outil_et_le_texte_du_tableau(tmp_path: Path, type_: str) -> None:
    """REQ-149 : un élément sans outil ni texte affiche ceux de son type (technical.md §4.7)."""
    analyse = analyse_entiere()
    analyse["elements"][3]["type"] = type_
    assert consignes(tmp_path, analyse)["La trame du bas"] == CONSIGNES_DU_TABLEAU[type_]


def test_req149_une_partie_sans_consigne_affiche_celle_du_type_de_son_element(
    tmp_path: Path,
) -> None:
    """REQ-149 REQ-147 : les parties de `p2`, un personnage, affichent la consigne de ce type ;
    le texte déclaré d'une partie remplace seulement son texte."""
    analyse = p2_en_parties(rect(195, 75, 244, 119), rect(195, 120, 244, 164), SEQUENCE_EN_PARTIES)
    analyse["elements"][2]["parties"][1]["texte"] = "<ul><li>Les jambes.</li></ul>"
    etapes = consignes(tmp_path, analyse)
    assert etapes["Le haut du second personnage"] == CONSIGNES_DU_TABLEAU["personnage"]
    assert etapes["Le bas du second personnage"] == (
        "HB, léger",
        "<ul><li>Les jambes.</li></ul>",
    )
