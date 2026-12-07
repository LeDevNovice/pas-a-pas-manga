"""Banc de la page livrée : `site/` servi en local avec Pyodide et la roue, sans service.

Le serveur local sert `site/` à la racine, la distribution épinglée de Pyodide sous `/pyodide/`
(`scripts/recuperer_pyodide.py` doit l'avoir téléchargée), la roue de `pas_a_pas`, construite pour
la session depuis les sources, sous `/roue/`, et les cases et analyses du test sous `/donnees/`.
Toute requête qui ne vise pas ce serveur est interrompue et notée.

Options locales (M3.11), pour composer une case qui ne doit pas entrer dans le dépôt :
`uv run --frozen pytest tests/navigateur --case <case> --analyse <analyse.json>`.
"""

import base64
import functools
import json
import subprocess
import sys
import threading
from collections.abc import Iterator
from dataclasses import dataclass
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from playwright.sync_api import Page, Route
from recuperer_pyodide import CACHE, EMPREINTES, construire_roue

RACINE = Path(__file__).resolve().parents[2]
DOSSIER_SITE = RACINE / "site"
SOURCES = RACINE / "src" / "pas_a_pas"


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--case", type=Path, help="case locale à composer aussi (avec --analyse)")
    parser.addoption("--analyse", type=Path, help="analyse JSON de la case locale")


@dataclass(frozen=True)
class Banc:
    adresse: str
    donnees: Path


class _Gestionnaire(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".mjs": "text/javascript",
        ".wasm": "application/wasm",
    }

    def __init__(self, *args: Any, montages: dict[str, Path], **kwargs: Any) -> None:
        self.montages = montages
        super().__init__(*args, directory=str(DOSSIER_SITE), **kwargs)

    def translate_path(self, path: str) -> str:
        for prefixe, dossier in self.montages.items():
            if path.startswith(prefixe):
                self.directory = str(dossier)
                return super().translate_path("/" + path.removeprefix(prefixe))
        return super().translate_path(path)

    def log_message(self, format: str, *args: Any) -> None:
        pass


@pytest.fixture(scope="session")
def banc(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Banc]:
    manquants = [nom for nom in EMPREINTES if not (CACHE / nom).exists()]
    assert not manquants, (
        f"Pyodide absent de {CACHE} ({', '.join(manquants)}) : "
        "lancer `uv run --frozen python scripts/recuperer_pyodide.py`"
    )
    roue = construire_roue(tmp_path_factory.mktemp("roue"))
    donnees = tmp_path_factory.mktemp("donnees")
    gestionnaire = functools.partial(
        _Gestionnaire,
        montages={"/pyodide/": CACHE, "/roue/": roue.parent, "/donnees/": donnees},
    )
    serveur = ThreadingHTTPServer(("127.0.0.1", 0), gestionnaire)
    fil = threading.Thread(target=serveur.serve_forever, daemon=True)
    fil.start()
    yield Banc(f"http://127.0.0.1:{serveur.server_address[1]}/", donnees)
    serveur.shutdown()
    serveur.server_close()


@pytest.fixture
def requetes_sortantes(page: Page, banc: Banc) -> list[str]:
    sortantes: list[str] = []

    def intercepter(route: Route) -> None:
        if route.request.url.startswith(banc.adresse):
            route.continue_()
        else:
            sortantes.append(route.request.url)
            route.abort()

    page.route("**/*", intercepter)
    return sortantes


def images_du_moteur(case: Path, analyse: Path) -> list[tuple[str, str, bytes | None]]:
    """Les étapes que compose le moteur en Python sur le poste : numéro, titre, image en PNG.

    Le moteur s'importe à plat depuis les sources, comme dans un dossier d'analyse, dans un
    processus à part ; la case est lue par Pillow et passée en tableau RGB, comme dans la page.
    """
    programme = (
        "import base64, io, json, sys\n"
        "sys.path[:0] = [sys.argv[1] + '/moteur', sys.argv[1]]\n"
        "import numpy as np\n"
        "from PIL import Image\n"
        "from composer import composer_pas_a_pas\n"
        "case = np.asarray(Image.open(sys.argv[2]).convert('RGB'))\n"
        "analyse = json.loads(open(sys.argv[3], encoding='utf8').read())\n"
        "def png(image):\n"
        "    if image is None: return None\n"
        "    tampon = io.BytesIO(); image.save(tampon, format='PNG')\n"
        "    return base64.b64encode(tampon.getvalue()).decode()\n"
        "p = composer_pas_a_pas(case, analyse)\n"
        "print(json.dumps([[e.numero, e.titre, png(e.image)] for e in p.etapes]))\n"
    )
    resultat = subprocess.run(
        [sys.executable, "-c", programme, str(SOURCES), str(case), str(analyse)],
        capture_output=True,
        text=True,
        check=True,
    )
    return [
        (numero, titre, None if image is None else base64.b64decode(image))
        for numero, titre, image in json.loads(resultat.stdout)
    ]


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    """`nom_case` parcourt la case synthétique, l'exemple et, en option locale, la case donnée."""
    if "nom_case" not in metafunc.fixturenames:
        return
    case, analyse = metafunc.config.getoption("case"), metafunc.config.getoption("analyse")
    if (case is None) != (analyse is None):
        raise pytest.UsageError("--case et --analyse vont ensemble")
    metafunc.parametrize("nom_case", ["synthetique", "exemple"] + (["locale"] if case else []))
