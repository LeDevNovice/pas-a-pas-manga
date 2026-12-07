"""La page livrée compose les étapes d'une case dans le navigateur (REQ-50, ADR-0009, CA-50).

Elle charge Pyodide et la roue de `pas_a_pas`, reçoit une case et son analyse par l'adresse
(`?case=…&analyse=…`), compose toutes les étapes sur l'appareil et les affiche en PNG.
Première moitié de CA-50 : la case synthétique de l'appétit 1 et l'exemple ; la case de test entière
demande le format v2 (M4.6).
"""

import base64
import io
import json
import re
import shutil
import time
from pathlib import Path

import numpy as np
import numpy.typing as npt
import pytest
from PIL import Image
from playwright.sync_api import Page, Route, expect
from recuperer_pyodide import RACINE
from test_moteur_caracterisation import (
    ANALYSE,
    BLOC_249,
    BLOC_251,
    BLOC_RESTE_79,
    BLOC_RESTE_80,
    HACHURE_1,
    HACHURE_2,
    RECTANGLE,
)

from .conftest import Banc, images_du_moteur

# Pyodide, NumPy, SciPy, OpenCV, Pillow puis la composition, dans un Chromium sans accélération.
DELAI_MS = 300_000

RECUPERER_ETAPES = """async () => {
  const lire = (blob) => new Promise((resoudre) => {
    const lecteur = new FileReader();
    lecteur.onload = () => resoudre(lecteur.result.split(",")[1]);
    lecteur.readAsDataURL(blob);
  });
  return Promise.all([...document.querySelectorAll(".etape")].map(async (etape) => {
    const image = etape.querySelector("img");
    return [
      etape.dataset.numero,
      etape.querySelector("h2").textContent,
      image ? await lire(await (await fetch(image.src)).blob()) : null,
    ];
  }));
}"""


def poser_case(banc: Banc, nom_case: str, config: pytest.Config) -> tuple[Path, Path]:
    """Dépose la case et son analyse sous `/donnees/<nom_case>/` ; rend leurs chemins."""
    dossier = banc.donnees / nom_case
    dossier.mkdir(exist_ok=True)
    if nom_case == "synthetique":
        encre = (
            RECTANGLE | BLOC_249 | BLOC_251 | BLOC_RESTE_79 | BLOC_RESTE_80 | HACHURE_1 | HACHURE_2
        )
        case = dossier / "case.png"
        Image.fromarray(np.where(encre, 0, 255).astype(np.uint8)).save(case)
        analyse = dossier / "analyse.json"
        analyse.write_text(json.dumps(ANALYSE), encoding="utf8")
        return case, analyse
    if nom_case == "exemple":
        source_case = RACINE / "tests" / "donnees" / "exemple" / "case.jpg"
        source_analyse = RACINE / "tests" / "donnees" / "exemple" / "analyse.json"
    else:
        source_case, source_analyse = config.getoption("case"), config.getoption("analyse")
    case = dossier / f"case{source_case.suffix}"
    analyse = dossier / "analyse.json"
    shutil.copy(source_case, case)
    shutil.copy(source_analyse, analyse)
    return case, analyse


def ouvrir(page: Page, banc: Banc, case: Path, analyse: Path) -> None:
    def adresse(chemin: Path) -> str:
        return "/donnees/" + chemin.relative_to(banc.donnees).as_posix()

    page.goto(f"{banc.adresse}livree/?case={adresse(case)}&analyse={adresse(analyse)}")


def pixels(png: bytes) -> npt.NDArray[np.uint8]:
    with Image.open(io.BytesIO(png)) as image:
        assert image.format == "PNG"
        return np.asarray(image.convert("RGB"))


def test_req50_etapes_identiques_au_moteur(
    page: Page,
    banc: Banc,
    requetes_sortantes: list[str],
    nom_case: str,
    pytestconfig: pytest.Config,
) -> None:
    """REQ-50 : chaque étape composée dans Chromium est identique, pixel pour pixel, au moteur.

    CA-50, première moitié : mêmes étapes (numéro, titre), et chaque image affichée, une fois
    décodée, a exactement les pixels de l'image de la même étape rendue par le moteur en Python.
    """
    case, analyse = poser_case(banc, nom_case, pytestconfig)
    attendues = images_du_moteur(case, analyse)

    ouvrir(page, banc, case, analyse)
    expect(page.locator("#temps").or_(page.get_by_role("alert"))).to_be_visible(timeout=DELAI_MS)
    expect(page.get_by_role("alert")).to_be_hidden()
    obtenues = page.evaluate(RECUPERER_ETAPES)

    assert [(n, t) for n, t, _ in obtenues] == [(n, t) for n, t, _ in attendues]
    differentes = [
        numero
        for (numero, _, image), (_, _, attendue) in zip(obtenues, attendues, strict=True)
        if (image is None) != (attendue is None)
        or (
            image is not None
            and attendue is not None
            and not np.array_equal(pixels(base64.b64decode(image)), pixels(attendue))
        )
    ]
    assert differentes == []
    assert sum(image is not None for _, _, image in obtenues) == len(attendues) - 1
    assert requetes_sortantes == []


def test_page_affiche_le_temps_depuis_l_ouverture(
    page: Page, banc: Banc, requetes_sortantes: list[str], pytestconfig: pytest.Config
) -> None:
    """REQ-52 : une fois les étapes affichées, la page donne le temps écoulé depuis son ouverture.

    L'analyse arrive 10 s après la demande : le temps affiché compte ce retard, alors que la
    composition seule de la case synthétique en prend environ 4 dans Chromium.
    """
    case, analyse = poser_case(banc, "synthetique", pytestconfig)

    def retarder(route: Route) -> None:
        time.sleep(10)
        route.continue_()

    page.route("**/analyse.json", retarder)
    ouvrir(page, banc, case, analyse)
    expect(page.locator(".etape")).to_have_count(16, timeout=DELAI_MS)
    expect(page.locator("#temps")).to_be_visible()
    temps = page.locator("#temps")
    expect(temps).to_have_text(
        re.compile(r"Dernière étape composée \d+,\d s après l'ouverture de la page")
    )
    secondes = float(re.findall(r"\d+,\d", temps.inner_text())[0].replace(",", "."))
    assert secondes >= 10


def test_page_refuse_une_analyse_invalide(
    page: Page, banc: Banc, requetes_sortantes: list[str], pytestconfig: pytest.Config
) -> None:
    """REQ-50 : une analyse que le moteur refuse n'affiche aucune étape, mais la raison du refus."""
    case, analyse = poser_case(banc, "synthetique", pytestconfig)
    invalide = analyse.with_name("invalide.json")
    donnees = json.loads(analyse.read_text(encoding="utf8"))
    donnees["separations"] = [{"nom": "nuque", "points": [[100, 20]]}]
    invalide.write_text(json.dumps(donnees), encoding="utf8")

    ouvrir(page, banc, case, invalide)
    expect(page.get_by_role("alert")).to_contain_text(
        "La ligne de séparation « nuque » compte 1 point(s)", timeout=DELAI_MS
    )
    expect(page.locator(".etape")).to_have_count(0)
    expect(page.locator("#temps")).to_be_hidden()
