"""Récupère la distribution épinglée de Pyodide et construit la roue de `pas_a_pas`.

    uv run --frozen python scripts/recuperer_pyodide.py

ADR-0008, ADR-0009.
"""

import hashlib
import shutil
import subprocess
import urllib.request
from pathlib import Path

VERSION = "314.0.8"
SOURCE = f"https://cdn.jsdelivr.net/pyodide/v{VERSION}/full/"
RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / ".cache" / "pyodide" / VERSION

# Cœur de Pyodide : SHA-256 identiques dans pyodide-core-314.0.8.tar.bz2 (GitHub, pyodide/pyodide)
# et sur SOURCE. Paquets du moteur : SHA-256 de ce pyodide-lock.json, qui ne leur donne aucune
# autre dépendance.
EMPREINTES = {
    "pyodide.mjs": "1bb8cc14f9405aaa7cd4e00c12edd0a8539de9cc026618d6ee5a9663f367dc70",
    "pyodide.asm.mjs": "22514b8be6980e28a02c8b1d6387ce8dfe666fc4edf8d547cff5dce29ff4d972",
    "pyodide.asm.wasm": "e14d49ceca9b4a0e274ea918f3a898de2d3880b6e5573a6cfe1a2267ecc70329",
    "python_stdlib.zip": "2bd3394a145bfbbe5bbc9d9d6ab9136abbb986c6fef6c142b3a2962227aa5c28",
    "pyodide-lock.json": "5dc2fc119108bc148c7457dc86e7675b5c87e1cafd420b9c34c1eaef7b36c010",
    "numpy-2.4.6-cp314-cp314-pyemscripten_2026_0_wasm32.whl": (
        "a292c1f5d7d8a2208cd5e94fc467604c131cabcd2fc14fed6eefde121e7fabdf"
    ),
    "scipy-1.18.0-cp314-cp314-pyemscripten_2026_0_wasm32.whl": (
        "17ee329a957863516d1bb6a6aaa0c60576fac027e9cd3d43de27f58b5b599b50"
    ),
    "pillow-12.2.0-cp314-cp314-pyemscripten_2026_0_wasm32.whl": (
        "e29838b7a756e4ee0f27a9cfa9a387ee0dfa2e9dd44be2dd595130b9f9d93ac3"
    ),
    "opencv_python-4.11.0.86-cp314-cp314-pyemscripten_2026_0_wasm32.whl": (
        "469a8ba6758ec4e0bce12436da977a1db3a953e320927c3f55ca6233a5d20acf"
    ),
}


class EmpreinteDifferente(Exception):
    """Un fichier n'a pas l'empreinte SHA-256 épinglée."""


def recuperer(source: str, cache: Path, empreintes: dict[str, str]) -> list[str]:
    """Télécharge dans `cache` chaque fichier de `empreintes` qui n'y est pas encore ;
    rend les noms téléchargés."""
    cache.mkdir(parents=True, exist_ok=True)
    telecharges = []
    for nom in empreintes:
        chemin = cache / nom
        if chemin.exists():
            _controler(chemin, nom, empreintes[nom])
            continue
        partiel = cache / (nom + ".partiel")
        try:
            with urllib.request.urlopen(source + nom) as reponse, partiel.open("wb") as sortie:
                shutil.copyfileobj(reponse, sortie)
            _controler(partiel, nom, empreintes[nom])
        except BaseException:
            partiel.unlink(missing_ok=True)
            raise
        partiel.replace(chemin)
        telecharges.append(nom)
    return telecharges


def _controler(chemin: Path, nom: str, attendue: str) -> None:
    with chemin.open("rb") as fichier:
        obtenue = hashlib.file_digest(fichier, "sha256").hexdigest()
    if obtenue != attendue:
        raise EmpreinteDifferente(f"{nom} : SHA-256 {obtenue}, épinglée {attendue}")


def construire_roue(dossier: Path) -> Path:
    """Construit la roue de `pas_a_pas` dans `dossier` et rend son chemin. Pyodide l'installe
    sans ses dépendances (`deps=False`) : NumPy, OpenCV, SciPy et Pillow viennent de Pyodide."""
    subprocess.run(
        ["uv", "build", "--wheel", "--quiet", "--out-dir", str(dossier)], cwd=RACINE, check=True
    )
    (roue,) = dossier.glob("pas_a_pas-*.whl")
    return roue


def main() -> None:
    telecharges = recuperer(SOURCE, CACHE, EMPREINTES)
    print(
        f"Pyodide {VERSION} : {len(telecharges)} fichier(s) téléchargé(s), "
        f"{len(EMPREINTES)} contrôlé(s) dans {CACHE.relative_to(RACINE)}"
    )
    roue = construire_roue(RACINE / "dist")
    print(f"Roue : {roue.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
