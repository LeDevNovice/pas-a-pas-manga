"""Tests de caractérisation du moteur hérité du test Itachi (technical.md §2).

Ils fixent le comportement actuel, défauts compris, avant que B1 ne le change : aucun ne prouve
une exigence. M1.8 a changé l'attribution des aplats (morceaux d'aplat, plus de seuil de 80 px :
REQ-11, REQ-17, prouvés dans `test_separations.py`) ; les comptes qui en dépendent suivent.
Les outils sont lancés comme dans un dossier d'analyse (`python outils/<outil>.py`),
après la copie que décrit `pas_a_pas.moteur`.

La case est synthétique : la case de test commune de product.md §4 (200 × 100 px, rectangle noir
de x = 40 à 159 et y = 30 à 69), plus des aplats autour des seuils de 250 px (`couches.py`) et de
80 px (ancien seuil de `moteur.py`), et deux hachures. Les blocs autour des seuils sont des
« capsules » : la dilatation d'un rectangle par le noyau elliptique 9 × 9 de `couches.py`, qu'une
ouverture par ce même noyau laisse intacte ; leur surface est donc exactement celle de l'aplat.
"""

import copy
import json
import re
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

OUTILS = (
    "moteur",
    "separations",
    "couches",
    "mesurer",
    "grille",
    "verifier",
    "composer",
    "construire",
)

Masque = npt.NDArray[np.bool_]


def preparer_dossier_analyse(dossier: Path) -> None:
    """Copie moteur, outils et `analyse` dans `outils/`, et le format d'analyse à la racine."""
    source = Path(pas_a_pas.moteur.__file__).parent
    (dossier / "outils").mkdir(parents=True)
    for outil in OUTILS:
        shutil.copy(source / f"{outil}.py", dossier / "outils" / f"{outil}.py")
    for police in ("DejaVuSans-Bold.ttf", "DejaVuSans-Bold.LICENSE"):
        shutil.copy(source / police, dossier / "outils" / police)
    shutil.copy(pas_a_pas.analyse.__file__, dossier / "outils" / "analyse.py")
    shutil.copy(source / "SCHEMA.md", dossier / "SCHEMA.md")


def capsule(y: int, hauteur: int, x: int, longueur: int) -> Masque:
    graine = np.zeros((100, 200), np.uint8)
    graine[y : y + hauteur, x : x + longueur] = 1
    noyau = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    return np.asarray(cv2.dilate(graine, noyau), dtype=bool)


RECTANGLE = np.zeros((100, 200), bool)
RECTANGLE[30:70, 40:160] = True
BLOC_249 = capsule(10, 5, 10, 13)  # sous le seuil de 250 : reste du trait
BLOC_251 = capsule(10, 3, 50, 17)  # au-dessus : aplat
BLOC_RESTE_79 = capsule(82, 5, 10, 17)  # aplat de 301 px, 79 px hors des zones à omettre
BLOC_RESTE_80 = capsule(84, 2, 60, 30)  # aplat de 356 px, 80 px hors des zones à omettre
HACHURE_1 = np.zeros((100, 200), bool)
HACHURE_1[10, 180:190] = True
HACHURE_2 = np.zeros((100, 200), bool)
HACHURE_2[20, 180:190] = True


def rect(x0: int, y0: int, x1: int, y1: int) -> list[list[int]]:
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


ANALYSE: dict[str, Any] = {
    "personnage": {"nom": "Test", "polygones": [rect(0, 0, 199, 99)]},
    # Laissent 79 px (x = 6 à 12) du premier bloc du bas et 80 px (x = 70 à 77) du second.
    "a_omettre": [rect(13, 72, 40, 99), rect(50, 72, 69, 99), rect(78, 72, 98, 99)],
    "cadre": {
        "x0": 0,
        "y0": 0,
        "x1": 200,
        "y1": 100,
        "largeur_cm": 10,
        "hauteur_cm": 5,
        "feuille": "A4 paysage",
    },
    "preparation": "<ul><li>Prépare.</li></ul>",
    "masses": [{"nom": "bloc", "polygone": rect(40, 30, 159, 69)}],
    "axes": [{"nom": "axe", "points": [[40, 50], [159, 50]]}],
    "texte_masses": "<ul><li>Masses.</li></ul>",
    "reperes": [
        {"id": "A", "nom": "coin", "x": 40, "y": 30},
        {"id": "B", "nom": "autre coin", "x": 159, "y": 69},
    ],
    "tete": {"cercles": [{"cx": 70, "cy": 50, "r": 15}], "texte": "<ul><li>Tête.</li></ul>"},
    "corps": {
        "lignes": [{"nom": "ligne", "points": [[110, 30], [110, 69]]}],
        "texte": "<ul><li>Corps.</li></ul>",
    },
    "controles": {
        "c1": {
            "titre": "Contrôle n° 1",
            "mesures": [{"texte": "AB", "lignes": [[40, 30], [159, 69]]}],
        },
        "c2": {
            "titre": "Contrôle n° 2",
            "mesures": [{"texte": "L", "lignes": [[40, 30], [159, 30]]}],
        },
    },
    "parties": [
        {
            "id": "cheveux",
            "titre": "Les cheveux",
            "groupe": "tete",
            "polygones": [rect(0, 0, 109, 99)],
            "texte": "<ul><li>C.</li></ul>",
            "pourquoi": "P.",
        },
        {
            "id": "vetement",
            "titre": "Le vêtement",
            "groupe": "corps",
            "polygones": [rect(110, 0, 199, 99)],
            "texte": "<ul><li>V.</li></ul>",
            "pourquoi": "P.",
        },
    ],
    "separations": [{"nom": "nuque", "points": [[100, 20], [100, 80]]}],
    "sequence_croquis": ["cheveux", "vetement"],
}


@pytest.fixture(scope="module")
def dossier(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Un dossier d'analyse prêt : outils copiés, case, analyse, couches calculées."""
    dossier = tmp_path_factory.mktemp("analyse")
    preparer_dossier_analyse(dossier)
    encre = RECTANGLE | BLOC_249 | BLOC_251 | BLOC_RESTE_79 | BLOC_RESTE_80 | HACHURE_1 | HACHURE_2
    case = np.where(encre, 0, 255).astype(np.uint8)
    # Contenu PNG sous le nom attendu par les outils : sans perte, les comptes restent exacts.
    Image.fromarray(case).save(dossier / "case.jpg", format="PNG")
    (dossier / "analyse.json").write_text(json.dumps(ANALYSE), encoding="utf8")
    lancer(dossier, "couches.py")
    return dossier


def lancer(dossier: Path, outil: str, *arguments: str) -> str:
    resultat = subprocess.run(
        [sys.executable, f"outils/{outil}", *arguments],
        cwd=dossier,
        capture_output=True,
        text=True,
        check=True,
    )
    return resultat.stdout


def couches(dossier: Path) -> dict[str, Masque]:
    with np.load(dossier / "couches.npz") as fichier:
        return {nom: fichier[nom].astype(bool) for nom in fichier.files}


def masques_du_moteur(dossier: Path) -> dict[str, Any]:
    """Les masques `Moteur.M` (en listes de pixels) et le compteur, lus dans un processus à part."""
    programme = (
        "import sys, json; sys.path.insert(0, 'outils')\n"
        "import numpy as np\n"
        "from moteur import Moteur, charger, charger_couches\n"
        "E = Moteur(charger(), charger_couches())\n"
        "print(json.dumps({'M': {k: np.argwhere(v).tolist() for k, v in E.M.items()},"
        " 'couverture': int(E.couverture)}))\n"
    )
    resultat = subprocess.run(
        [sys.executable, "-c", programme], cwd=dossier, capture_output=True, text=True, check=True
    )
    donnees: dict[str, Any] = json.loads(resultat.stdout)
    return donnees


def pixels(masque: Masque) -> set[tuple[int, int]]:
    return {(int(y), int(x)) for y, x in np.argwhere(masque)}


def test_couches_comptes(dossier: Path) -> None:
    """Caractérisation : couches.py affiche la taille et les comptes de chaque couche."""
    sortie = lancer(dossier, "couches.py")
    # encre : 4 800 + 249 + 251 + 301 + 356 + 2 × 10 ; aplats : 4 800 + 251 + 301 + 356.
    assert sortie == "taille 200 100 encre 5977 aplats 5708 traits 269 petits 20\n"
    for nom in ("aplats", "traits", "petits"):
        assert (dossier / f"couche_{nom}.png").is_file()


def test_couches_en_memoire_identiques_au_fichier(
    dossier: Path, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Caractérisation : `calculer_couches` rend, depuis la case en tableau, celles de couches.npz.

    Appelée hors du dossier d'analyse : elle ne lit aucun fichier (technical.md §2.1, ADR-0009).
    """
    case = np.asarray(Image.open(dossier / "case.jpg").convert("L"))
    monkeypatch.chdir(tmp_path)
    from pas_a_pas.moteur.couches import calculer_couches

    en_memoire = calculer_couches(case)
    with np.load(dossier / "couches.npz") as fichier:
        assert set(en_memoire) == set(fichier.files)
        for nom in fichier.files:
            assert en_memoire[nom].dtype == fichier[nom].dtype
            assert np.array_equal(en_memoire[nom], fichier[nom]), nom
    assert list(tmp_path.iterdir()) == []


def test_couches_seuil_250(dossier: Path) -> None:
    """Caractérisation : un bloc de 251 px est un aplat, un bloc de 249 px reste du trait."""
    c = couches(dossier)
    assert pixels(c["aplats"] & BLOC_251) == pixels(BLOC_251)
    assert not (c["aplats"] & BLOC_249).any()
    assert pixels(c["lines"] & BLOC_249) == pixels(BLOC_249)


def test_couches_rectangle_entier_en_aplat(dossier: Path) -> None:
    """Caractérisation : les coins du rectangle, rognés par l'ouverture, reviennent à l'aplat."""
    c = couches(dossier)
    assert pixels(c["aplats"] & RECTANGLE) == pixels(RECTANGLE)


def test_couches_chaque_hachure_comptee(dossier: Path) -> None:
    """Glossaire « Hachure » (CONTEXT.md) : tout trait court et isolé est une hachure, la première
    trouvée comprise (corrigé avant M4.15 : elle était écartée et restait au trait, REQ-148)."""
    c = couches(dossier)
    assert pixels(c["small"]) == pixels(HACHURE_1 | HACHURE_2)


def test_attribution_aplats_par_morceau(dossier: Path) -> None:
    """Caractérisation : nuque coupe le rectangle, son morceau de droite va à vetement (CA-11)."""
    M = masques_du_moteur(dossier)["M"]
    assert set(M) == {"cheveux", "vetement", "_hachures", "_aplat_cheveux", "_aplat_vetement"}
    droite = RECTANGLE.copy()
    droite[:, :101] = False
    assert {(y, x) for y, x in M["_aplat_vetement"]} == pixels(droite)


def test_attribution_sans_seuil(dossier: Path) -> None:
    """Caractérisation : les aplats de 80 px et de 79 px sont attribués tous deux (REQ-17)."""
    M = masques_du_moteur(dossier)["M"]
    reste_80 = BLOC_RESTE_80.copy()
    reste_80[:, list(range(0, 70)) + list(range(78, 200))] = False
    reste_79 = BLOC_RESTE_79.copy()
    reste_79[:, 13:] = False
    assert len(pixels(reste_80)) == 80 and len(pixels(reste_79)) == 79
    gauche = RECTANGLE.copy()
    gauche[:, 101:] = False
    aplat = {(y, x) for y, x in M["_aplat_cheveux"]}
    assert aplat == pixels(gauche) | pixels(BLOC_251) | pixels(reste_80) | pixels(reste_79)


def test_compteur(dossier: Path) -> None:
    """Caractérisation : `E.couverture`, l'encre hors de tout masque du moteur, vaut 0.

    Depuis M1.10, `construire.py` compte sur les seuls masques que ses étapes dessinent
    (REQ-14, prouvé dans `test_separations.py`) ; `verifier.py` garde ce compte sur tous les
    masques.
    """
    assert masques_du_moteur(dossier)["couverture"] == 0


@pytest.mark.parametrize(
    ("arguments", "image"),
    [
        ((), "verif_construction.jpg"),
        (("partie:cheveux",), "verif_partie_cheveux.jpg"),
        (("controle:c1",), "verif_controle_c1.jpg"),
        (("construction", "30", "20", "170", "80"), "verif_construction.jpg"),
    ],
)
def test_verifier(dossier: Path, arguments: tuple[str, ...], image: str) -> None:
    """Caractérisation : verifier.py écrit son image et affiche l'échelle et le compteur."""
    (dossier / image).unlink(missing_ok=True)
    sortie = lancer(dossier, "verifier.py", *arguments)
    assert sortie == (f"{image} | échelle 20.0 px/cm | encre du personnage non couverte : 0 px\n")
    assert (dossier / image).is_file()


def test_verifier_parties(dossier: Path) -> None:
    """Caractérisation : verifier.py parties compte les pixels de chaque partie et des hachures."""
    sortie = lancer(dossier, "verifier.py", "parties")
    # cheveux : le bloc de 249 px, plus le bord (5 px d'épaisseur) de ses quatre aplats, dont le
    # morceau x = 40 à 100 (2 440 − 57 × 36 = 388 px) et le reste de 79 px (62 px) ;
    # vetement : le bord du morceau x = 101 à 159 (2 360 − 55 × 36 = 380 px) ; les deux hachures
    # (2 × 10 px) vont aux hachures.
    assert sortie == (
        "verif_parties.jpg | échelle 20.0 px/cm | encre du personnage non couverte : 0 px\n"
        "  cheveux               883 px\n"
        "  vetement              380 px\n"
        "  (hachures)             20 px\n"
    )


def test_mesurer_point(dossier: Path) -> None:
    """Caractérisation : mesurer.py point convertit un point en cm depuis le coin du cadre."""
    assert lancer(dossier, "mesurer.py", "point", "40", "30") == "(2.0 ; 1.5) cm\n"


def test_mesurer_partie(dossier: Path) -> None:
    """Caractérisation : mesurer.py donne les extrémités des traits d'une partie."""
    assert lancer(dossier, "mesurer.py", "vetement") == (
        "380 px : gauche (101,30)px=(5.0;1.5)cm | droite (159,30)px=(8.0;1.5)cm"
        " | haut (101,30)px=(5.0;1.5)cm | bas (101,69)px=(5.0;3.5)cm\n"
    )


def test_mesurer_partie_inconnue_refusee(dossier: Path) -> None:
    """Caractérisation : mesurer.py s'arrête en erreur sur une partie absente de l'analyse."""
    resultat = subprocess.run(
        [sys.executable, "outils/mesurer.py", "inconnue"],
        cwd=dossier,
        capture_output=True,
        text=True,
    )
    assert resultat.returncode != 0
    assert "KeyError: 'inconnue'" in resultat.stderr


def test_grille(dossier: Path) -> None:
    """Caractérisation : grille.py agrandit le recadrage (facteur 4 au plus) et l'écrit."""
    assert (
        lancer(dossier, "grille.py", "0", "0", "200", "100", "20", "g.jpg") == "g.jpg (800, 400)\n"
    )
    with Image.open(dossier / "g.jpg") as image:
        assert image.size == (800, 400)


def test_construire(dossier: Path) -> None:
    """Caractérisation : construire.py écrit la page, ses étapes et affiche le compteur.

    Le compteur porte sur ce que les étapes dessinent (M1.10, décision Q3) : ici, tout.
    """
    sortie = lancer(dossier, "construire.py", "sortie.html")
    assert re.fullmatch(r"sortie\.html \d+ Ko, 16 écrans, couverture non couverte = 0\n", sortie)
    page = (dossier / "sortie.html").read_text(encoding="utf8")
    titres = [
        re.sub(r"<[^>]+>", " ", t).strip().split(maxsplit=1)
        for t in re.findall(r"<h3>.*?</h3>", page)
    ]
    assert titres == [
        ["00", "Préparer et cadrer"],
        ["01", "Le cadre et les tiers"],
        ["02", "Les grandes masses et les axes"],
        ["03", "Les repères clés"],
        ["04", "✔ Contrôle n° 1"],
        ["05", "La tête en volume"],
        ["06", "Le corps en volume"],
        ["07", "✔ Contrôle n° 2"],
        ["08", "Les cheveux"],
        ["09", "Le vêtement"],
        ["10", "Repasser le trait : la tête"],
        ["11", "Repasser le trait : le corps"],
        ["12", "Les aplats : la tête"],
        ["13", "Les aplats : le corps"],
        ["14", "Les hachures"],
        ["15", "Gommer et contrôle final"],
    ]
    etapes = sorted(p.name for p in (dossier / "etapes").iterdir())
    assert etapes == [f"etape-{n:02d}.jpg" for n in range(1, 16)]


# SHA-256 des images d'étape (JPEG, qualité 82) écrites par construire.py sur la case synthétique,
# relevées en M3.9 quand la police passe en mise en page BASIC (identité avec Pyodide, REQ-50).
# Avant M3.9, seul le texte des images différait : les tracés étaient ceux d'avant M3.6.
# Avant M4.15, 09 à 14 dessinaient la première hachure au vêtement : elle va désormais aux hachures.
IMAGES_ETAPES = {
    "01": "3bab81601d833e34a0b482d40474c7d7308dfc7241ca22952dd22aae7acbc972",
    "02": "52f53fe41fdb0f63c7604a23eb6c30d39adb9fc0435ede2eda8f6fbb4e90f2df",
    "03": "5a1f3a21fdf6fa870463841bfd510c4a4f7422dd2b12ea88c707b01912d26d50",
    "04": "40663a86ebb8eb9c1121de469ea5eb767edd4947c10c05c4e4cb30822fba706a",
    "05": "ccf6cc1f22919ee18134103de5eb6f308167150b975a9ccb4da6f35c5c952b43",
    "06": "8bc196e279c79bcce2f613b9041a87a5a11651b7022742f09e4db1236b648526",
    "07": "2e482492c919a9be2f0538252a1ff7c655750684989cb7b61911bc1851c37084",
    "08": "df7455e3defe828c5c6b23315925a91338f19fb0562e9971a810121a2e8c82cb",
    "09": "b9613b264854dee7d6d58dd6faf3a237c0692d578c8a377245ab3815541cc2c0",
    "10": "6b61ff5717012228799284933c7dbdbf70868c67b5d073804346cefb055a24c8",
    "11": "c8aa6a5b893e2294a6dd12581365ff03b0d8a356c36aa445b3f1ad8aff65bd1a",
    "12": "e6d5f9a133ff74ce094c91739627c486dd20085fe7dc2b5259475b0636a7b25c",
    "13": "da3995aecf1ff4190efa78b91ed3e95b15a00251d837c3a190dcb75afebc4b8e",
    "14": "c68ca0c4ca5fc5697fb704b897562822f3373fde6de05e32294fbd03137fbcd0",
    "15": "b4f064ca851f550bab0d7e244aa0f548b6f206cde7d9f55fd58bf230ed609456",
}


def composer_ailleurs(
    dossier: Path, ailleurs: Path, analyse: dict[str, Any]
) -> subprocess.CompletedProcess[str]:
    """Lance `composer_pas_a_pas` depuis `ailleurs`, sur la case du dossier et `analyse`.

    Le programme lit lui-même la case et passe l'analyse en argument : seul le cœur tourne dans
    `ailleurs`. Il affiche, par étape, le numéro, le titre et le SHA-256 de l'image en JPEG.
    """
    programme = (
        "import hashlib, io, json, sys\n"
        "sys.path.insert(0, sys.argv[1] + '/outils')\n"
        "import numpy as np\n"
        "from PIL import Image\n"
        "case = np.asarray(Image.open(sys.argv[1] + '/case.jpg').convert('RGB'))\n"
        "from composer import composer_pas_a_pas\n"
        "p = composer_pas_a_pas(case, json.loads(sys.argv[2]))\n"
        "def empreinte(image):\n"
        "    if image is None: return None\n"
        "    tampon = io.BytesIO(); image.save(tampon, format='JPEG', quality=82)\n"
        "    return hashlib.sha256(tampon.getvalue()).hexdigest()\n"
        "print(json.dumps({'etapes': [[e.numero, e.titre, empreinte(e.image)] for e in p.etapes],"
        " 'encre_non_dessinee': p.encre_non_dessinee}))\n"
    )
    return subprocess.run(
        [sys.executable, "-c", programme, str(dossier), json.dumps(analyse)],
        cwd=ailleurs,
        capture_output=True,
        text=True,
    )


def test_composer_images_identiques_a_construire(dossier: Path, tmp_path: Path) -> None:
    """Caractérisation : `composer_pas_a_pas` rend les images d'étape épinglées de construire.py.

    Depuis la case en tableau et l'analyse en dict, hors du dossier d'analyse : le cœur ne lit ni
    n'écrit de fichier (technical.md §2.1, ADR-0009). Mêmes titres que la page de `test_construire`,
    l'étape 00 sans image, et l'encre non dessinée à 0 comme son compteur.
    """
    resultat = composer_ailleurs(dossier, tmp_path, ANALYSE)
    assert resultat.returncode == 0, resultat.stderr
    pas_a_pas = json.loads(resultat.stdout)
    etapes = pas_a_pas["etapes"]
    assert [titre for _, titre, _ in etapes][:3] == [
        "Préparer et cadrer",
        "Le cadre et les tiers",
        "Les grandes masses et les axes",
    ]
    assert len(etapes) == 16
    assert etapes[0][2] is None
    assert {numero: image for numero, _, image in etapes[1:]} == IMAGES_ETAPES
    assert pas_a_pas["encre_non_dessinee"] == 0
    assert list(tmp_path.iterdir()) == []


def test_composer_refuse_une_analyse_invalide(dossier: Path, tmp_path: Path) -> None:
    """Caractérisation : une analyse invalide lève AnalyseInvalide, sans sortir du programme.

    Le cœur ne fait pas `sys.exit` comme `charger` : c'est à son appelant de rendre l'erreur.
    """
    analyse = copy.deepcopy(ANALYSE)
    analyse["separations"] = [{"nom": "nuque", "points": [[100, 20]]}]
    resultat = composer_ailleurs(dossier, tmp_path, analyse)
    assert resultat.returncode != 0
    assert "AnalyseInvalide: La ligne de séparation « nuque » compte 1 point(s)" in resultat.stderr
    assert resultat.stdout == ""
