"""La case synthétique de 4 000 × 1 910 px, son temps dans Chromium et la commande de service sur le
réseau local (REQ-52, CA-52). La limite de 30 s se mesure à la main sur le téléphone de référence
(M3.11 ; technical.md §5.1, mesures hors CI) : ce test n'y compare pas le temps de Chromium.
"""

import ipaddress
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
from case_synthetique import generer_case_synthetique
from PIL import Image
from playwright.sync_api import Page, expect
from recuperer_pyodide import RACINE

from .conftest import Banc
from .test_page_livree import DELAI_MS, ouvrir

TEMPS = re.compile(r"Dernière étape composée (\d+),(\d) s après l'ouverture de la page")


def test_req52_case_de_4000_px_composee_dans_chromium_avec_son_temps(
    page: Page, banc: Banc, requetes_sortantes: list[str]
) -> None:
    """REQ-52 : case synthétique de 4 000 × 1 910 px ; la page affiche son temps de composition.

    CA-52 : la case générée a la taille de la case du cas d'acceptation et de l'encre en aplats, en
    traits et en hachures ; dans Chromium, la page compose toutes ses étapes et affiche le temps
    écoulé entre l'ouverture et la dernière étape composée.
    """
    dossier = banc.donnees / "case_4000"
    dossier.mkdir()
    case, analyse = generer_case_synthetique(dossier)

    with Image.open(case) as image:
        assert image.size == (4000, 1910)
        gris = np.asarray(image.convert("L"))
    encre = gris < 128
    assert 0.02 < encre.mean() < 0.5

    ouvrir(page, banc, case, analyse)
    expect(page.locator("#temps").or_(page.get_by_role("alert"))).to_be_visible(
        timeout=2 * DELAI_MS
    )
    expect(page.get_by_role("alert")).to_be_hidden()
    expect(page.locator("#temps")).to_have_text(TEMPS)
    titres = page.locator(".etape h2").all_text_contents()
    assert {"Les aplats : la tête", "Les aplats : le corps", "Les hachures"} <= set(titres)
    assert len(titres) >= 30
    assert requetes_sortantes == []


def test_req52_commande_de_service_donne_une_adresse_du_reseau_local(tmp_path: Path) -> None:
    """REQ-52 : la commande de service affiche l'adresse de la page sur le réseau local.

    Pour que Grégory l'ouvre sur le téléphone de référence : l'adresse n'est pas celle de la
    boucle locale, et la page, la case de 4 000 × 1 910 px et son analyse y répondent.
    """
    commande = subprocess.Popen(
        [sys.executable, str(RACINE / "scripts" / "servir_livree.py"), "--port", "0"],
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        assert commande.stdout is not None
        ligne = commande.stdout.readline()
        trouvee = re.search(r"http://\S+", ligne)
        assert trouvee, ligne
        adresse = urllib.parse.urlsplit(trouvee[0])
        assert adresse.hostname is not None
        assert not ipaddress.ip_address(adresse.hostname).is_loopback
        assert not ipaddress.ip_address(adresse.hostname).is_unspecified

        with urllib.request.urlopen(trouvee[0]) as reponse:
            assert "Votre pas-à-pas" in reponse.read().decode()
        parametres = urllib.parse.parse_qs(adresse.query)
        racine = f"http://{adresse.netloc}"
        with urllib.request.urlopen(racine + parametres["case"][0]) as reponse:
            (tmp_path / "case.png").write_bytes(reponse.read())
        with Image.open(tmp_path / "case.png") as image:
            assert image.size == (4000, 1910)
        with urllib.request.urlopen(racine + parametres["analyse"][0]) as reponse:
            assert reponse.status == 200
    finally:
        commande.terminate()
        commande.wait(timeout=10)
