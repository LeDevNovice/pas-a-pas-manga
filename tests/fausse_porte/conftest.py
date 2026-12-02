"""Banc de bout en bout de la fausse porte : `site/` servi en local, réseau sortant intercepté.

technical.md §5 : le service de formulaire et la mesure d'audience ne sont jamais appelés pour
de vrai.
Toute requête qui ne vise pas le serveur local est interrompue et notée dans `requetes_sortantes`.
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
        else:
            sortantes.append(route.request.url)
            route.abort()

    page.route("**/*", intercepter)
    return sortantes


@pytest.fixture
def fausse_porte(page: Page, adresse_site: str, requetes_sortantes: list[str]) -> Page:
    page.goto(adresse_site)
    return page
