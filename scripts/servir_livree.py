"""Sert la page livrée en local, sans service : `site/` à la racine, la distribution épinglée de
Pyodide sous `/pyodide/` (`scripts/recuperer_pyodide.py` doit l'avoir téléchargée), la roue de
`pas_a_pas` sous `/roue/` et les cases et analyses sous `/donnees/`.
"""

import functools
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from recuperer_pyodide import CACHE, RACINE

DOSSIER_SITE = RACINE / "site"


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


def servir(hote: str, port: int, dossier_roue: Path, donnees: Path) -> ThreadingHTTPServer:
    """Démarre le serveur sur `hote`:`port` (0 : un port libre) dans un fil à part et le rend."""
    gestionnaire = functools.partial(
        _Gestionnaire,
        montages={"/pyodide/": CACHE, "/roue/": dossier_roue, "/donnees/": donnees},
    )
    serveur = ThreadingHTTPServer((hote, port), gestionnaire)
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    return serveur
