"""Tests du script qui récupère Pyodide épinglé et construit la roue (ADR-0008, ADR-0009).

La source est un dossier local lu par `file://` : aucun test ne touche au réseau.
"""

import hashlib
import zipfile
from pathlib import Path

import pytest
import recuperer_pyodide
from recuperer_pyodide import EmpreinteDifferente, recuperer


def _source(dossier: Path, contenus: dict[str, bytes]) -> tuple[str, dict[str, str]]:
    """Écrit les fichiers dans `dossier` ; rend son adresse `file://` et leurs empreintes."""
    dossier.mkdir()
    for nom, contenu in contenus.items():
        (dossier / nom).write_bytes(contenu)
    empreintes = {nom: hashlib.sha256(contenu).hexdigest() for nom, contenu in contenus.items()}
    return dossier.as_uri() + "/", empreintes


CONTENUS = {"pyodide.mjs": b"export const a = 1;\n", "paquet.whl": b"PK roue"}


def test_premier_passage_telecharge_chaque_fichier_dans_le_cache(tmp_path: Path) -> None:
    """Le premier passage télécharge chaque fichier épinglé dans le cache, contenu intact."""
    source, empreintes = _source(tmp_path / "source", CONTENUS)
    cache = tmp_path / "cache"

    telecharges = recuperer(source, cache, empreintes)

    assert sorted(telecharges) == sorted(CONTENUS)
    assert {f.name: f.read_bytes() for f in cache.iterdir()} == CONTENUS


def test_second_passage_ne_telecharge_rien(tmp_path: Path) -> None:
    """Lancé une seconde fois, le script ne télécharge rien : tout est déjà dans le cache."""
    source, empreintes = _source(tmp_path / "source", CONTENUS)
    cache = tmp_path / "cache"
    recuperer(source, cache, empreintes)
    for fichier in (tmp_path / "source").iterdir():
        fichier.unlink()

    assert recuperer(source, cache, empreintes) == []
    assert {f.name: f.read_bytes() for f in cache.iterdir()} == CONTENUS


def test_empreinte_differente_au_telechargement_echoue_sans_rien_garder(tmp_path: Path) -> None:
    """Un fichier téléchargé dont l'empreinte diffère fait échouer le script ; il n'entre pas
    dans le cache."""
    source, empreintes = _source(tmp_path / "source", CONTENUS)
    (tmp_path / "source" / "paquet.whl").write_bytes(b"PK roue alteree")
    cache = tmp_path / "cache"

    with pytest.raises(EmpreinteDifferente, match="paquet.whl"):
        recuperer(source, cache, empreintes)

    assert not (cache / "paquet.whl").exists()
    assert [f.name for f in cache.iterdir() if f.name != "pyodide.mjs"] == []


def test_fichier_altere_dans_le_cache_echoue(tmp_path: Path) -> None:
    """Un fichier du cache dont l'empreinte diffère fait échouer le second passage."""
    source, empreintes = _source(tmp_path / "source", CONTENUS)
    cache = tmp_path / "cache"
    recuperer(source, cache, empreintes)
    (cache / "pyodide.mjs").write_bytes(b"export const a = 2;\n")

    with pytest.raises(EmpreinteDifferente, match="pyodide.mjs"):
        recuperer(source, cache, empreintes)


def test_empreintes_epinglees_couvrent_pyodide_et_les_paquets_du_moteur() -> None:
    """Les empreintes épinglées couvrent le cœur de Pyodide et les quatre paquets du moteur,
    pris dans la distribution de la version épinglée."""
    noms = set(recuperer_pyodide.EMPREINTES)

    assert recuperer_pyodide.VERSION == "314.0.8"
    assert {
        "pyodide.mjs",
        "pyodide.asm.mjs",
        "pyodide.asm.wasm",
        "python_stdlib.zip",
        "pyodide-lock.json",
    } <= noms
    for paquet in ("numpy-2.4.6-", "scipy-1.18.0-", "pillow-12.2.0-", "opencv_python-4.11.0.86-"):
        assert any(nom.startswith(paquet) and nom.endswith("_wasm32.whl") for nom in noms)
    assert all(len(e) == 64 and int(e, 16) >= 0 for e in recuperer_pyodide.EMPREINTES.values())


def test_construire_roue_rend_la_roue_du_paquet(tmp_path: Path) -> None:
    """La roue de `pas_a_pas` est construite dans le dossier donné et contient le moteur."""
    roue = recuperer_pyodide.construire_roue(tmp_path)

    assert roue.parent == tmp_path
    assert roue.name.startswith("pas_a_pas-") and roue.suffix == ".whl"
    with zipfile.ZipFile(roue) as archive:
        assert "pas_a_pas/moteur/composer.py" in archive.namelist()


def test_roue_limitee_aux_modules_du_navigateur(tmp_path: Path) -> None:
    """La roue ne contient du paquet que `analyse`, `moteur` et `empreinte` (ADR-0009) : les
    modules du poste et du service n'entrent pas dans le navigateur."""
    roue = recuperer_pyodide.construire_roue(tmp_path)

    with zipfile.ZipFile(roue) as archive:
        modules = {
            nom.split("/")[1]
            for nom in archive.namelist()
            if nom.startswith("pas_a_pas/") and nom != "pas_a_pas/"
        }

    assert modules <= {"__init__.py", "py.typed", "analyse.py", "moteur", "empreinte"}
