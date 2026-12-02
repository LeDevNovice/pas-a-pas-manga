"""Banc de bout en bout de la fausse porte : `site/` servi en local, réseau sortant intercepté.

technical.md §5 : le service de formulaire et la mesure d'audience ne sont jamais appelés pour
de vrai.
Toute requête qui ne vise pas le serveur local est interrompue et notée dans `requetes_sortantes`,
sauf celles de la mesure d'audience (GoatCounter), interrompues sans être notées : elles ont leurs
propres tests (fixture `visites`, CA-28, CA-36).
"""

import functools
import threading
from collections.abc import Iterator
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from playwright.sync_api import Page, Route

DOSSIER_SITE = Path(__file__).resolve().parents[2] / "site"


class _Silencieux(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        pass


@pytest.fixture(scope="session")
def adresse_site() -> Iterator[str]:
    gestionnaire = functools.partial(_Silencieux, directory=str(DOSSIER_SITE))
    serveur = ThreadingHTTPServer(("127.0.0.1", 0), gestionnaire)
    fil = threading.Thread(target=serveur.serve_forever, daemon=True)
    fil.start()
    yield f"http://127.0.0.1:{serveur.server_address[1]}/"
    serveur.shutdown()
    serveur.server_close()


@pytest.fixture
def requetes_sortantes(page: Page, adresse_site: str) -> list[str]:
    sortantes: list[str] = []

    def intercepter(route: Route) -> None:
        if route.request.url.startswith(adresse_site):
            route.continue_()
        elif route.request.url.startswith((SCRIPT_GOATCOUNTER, COMPTEUR_GOATCOUNTER)):
            route.abort()
        else:
            sortantes.append(route.request.url)
            route.abort()

    page.route("**/*", intercepter)
    return sortantes


@pytest.fixture
def fausse_porte(page: Page, adresse_site: str, requetes_sortantes: list[str]) -> Page:
    page.goto(adresse_site)
    return page


ADRESSE_PUBLIEE = "https://fausse-porte.test/"
SCRIPT_GOATCOUNTER = "https://gc.zgo.at/count.v5.js"
COMPTEUR_GOATCOUNTER = "https://pas-a-pas-manga.goatcounter.com/count"
# Copie exacte de https://gc.zgo.at/count.v5.js : son empreinte sha384 est celle que publie
# https://www.goatcounter.com/help/countjs-versions (relevé du 2026-12-02).
COPIE_SCRIPT = Path(__file__).resolve().parent / "count.v5.js"


@pytest.fixture
def visites(page: Page) -> list[str]:
    """Sert `site/` sous un nom non local et simule GoatCounter ; note chaque visite comptée.

    count.js ne compte rien sur 127.* ni localhost : la page doit avoir un nom public.
    """
    comptees: list[str] = []

    def servir_site(route: Route) -> None:
        chemin = route.request.url.removeprefix(ADRESSE_PUBLIEE).split("?")[0] or "index.html"
        route.fulfill(path=DOSSIER_SITE / chemin)

    def servir_script(route: Route) -> None:
        route.fulfill(
            path=COPIE_SCRIPT,
            content_type="text/javascript",
            headers={"Access-Control-Allow-Origin": "*"},
        )

    def compter(route: Route) -> None:
        comptees.append(route.request.url)
        route.fulfill(status=200, content_type="image/gif", body=b"")

    page.route(f"{ADRESSE_PUBLIEE}**", servir_site)
    page.route(SCRIPT_GOATCOUNTER, servir_script)
    page.route(f"{COMPTEUR_GOATCOUNTER}**", compter)
    return comptees
