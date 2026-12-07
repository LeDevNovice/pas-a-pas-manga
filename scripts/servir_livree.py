"""Sert la page livrée en local, sans service : `site/` à la racine, la distribution épinglée de
Pyodide sous `/pyodide/` (`scripts/recuperer_pyodide.py` doit l'avoir téléchargée), la roue de
`pas_a_pas` sous `/roue/` et les cases et analyses sous `/donnees/`.

Lancé seul, il sert la case synthétique de 4 000 × 1 910 px sur le réseau local, pour l'ouvrir sur
le téléphone de référence (REQ-52, M3.11) :

    uv run --frozen python scripts/servir_livree.py [--port 8000]
"""

import argparse
import functools
import socket
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from case_synthetique import generer_case_synthetique
from recuperer_pyodide import CACHE, RACINE, construire_roue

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


def adresse_reseau_local() -> str:
    """L'adresse IPv4 de l'interface par laquelle le poste sort vers le réseau.

    Un `connect` UDP n'envoie aucun paquet : il choisit seulement l'interface. 192.0.2.1 est une
    adresse de documentation (RFC 5737), jamais jointe.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sonde:
        sonde.connect(("192.0.2.1", 9))
        adresse: str = sonde.getsockname()[0]
        return adresse


def main() -> None:
    parametres = argparse.ArgumentParser(description=__doc__)
    parametres.add_argument("--port", type=int, default=8000, help="0 : un port libre")
    port = parametres.parse_args().port
    with tempfile.TemporaryDirectory() as temporaire:
        roue = construire_roue(Path(temporaire) / "roue")
        donnees = Path(temporaire) / "donnees"
        donnees.mkdir()
        case, analyse = generer_case_synthetique(donnees)
        serveur = servir("0.0.0.0", port, roue.parent, donnees)
        print(
            f"Page livrée sur le réseau local : http://{adresse_reseau_local()}:"
            f"{serveur.server_address[1]}/livree/?case=/donnees/{case.name}"
            f"&analyse=/donnees/{analyse.name}",
            flush=True,
        )
        print("Ctrl+C pour arrêter.", flush=True)
        try:
            threading.Event().wait()
        except KeyboardInterrupt:
            serveur.shutdown()
            serveur.server_close()


if __name__ == "__main__":
    main()
