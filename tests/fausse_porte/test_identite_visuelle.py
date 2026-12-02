"""Identité visuelle de la fausse porte (design.md §5, ligne M2.4) : faces, planche, cartouche."""

import re

import pytest
from playwright.sync_api import Page, ViewportSize, expect

ACCROCHE = (
    "Choisissez une case de manga. Recevez son pas-à-pas pour la redessiner au crayon, "
    "de la construction aux aplats."
)


def premiere_face(page: Page, selecteur: str) -> str:
    """La première famille de la pile `font-family` calculée de l'élément, sans guillemets."""
    pile: str = page.locator(selecteur).first.evaluate("(e) => getComputedStyle(e).fontFamily")
    return pile.split(",")[0].strip().strip("\"'")


def test_deux_faces_au_plus_hebergees_dans_le_site(fausse_porte: Page, adresse_site: str) -> None:
    """design.md §5.2 : une face d'affiche pour l'accroche, une face de texte pour le corps,
    deux au plus, chargées depuis `site/` et non remplacées par une police de secours."""
    page = fausse_porte
    polices: list[str] = []
    page.on("request", lambda r: polices.append(r.url) if r.resource_type == "font" else None)
    page.reload()
    page.evaluate("document.fonts.ready")

    faces = page.evaluate(
        "() => [...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family)"
    )
    familles = {famille.strip("\"'") for famille in faces}
    affiche = premiere_face(page, f"text={ACCROCHE}")
    texte = premiere_face(page, "body")

    assert affiche != texte
    assert {affiche, texte} == familles
    assert polices != []
    assert all(url.startswith(adresse_site) for url in polices), polices


TELEPHONE: ViewportSize = {"width": 390, "height": 844}
ORDINATEUR: ViewportSize = {"width": 1440, "height": 900}


def taille(page: Page, selecteur: str) -> float:
    return float(
        page.locator(selecteur).first.evaluate("(e) => parseFloat(getComputedStyle(e).fontSize)")
    )


@pytest.mark.parametrize("ecran", [TELEPHONE, ORDINATEUR], ids=["telephone", "ordinateur"])
def test_accroche_en_ligne_d_affiche_et_nom_en_petit(
    fausse_porte: Page, ecran: ViewportSize
) -> None:
    """design.md §5.3 (critique F19) : la première phrase de la promesse est l'accroche, au moins
    deux fois la taille du corps ; le nom est en petit, comme un titre de série dans la marge."""
    page = fausse_porte
    page.set_viewport_size(ecran)

    accroche = taille(page, f"text={ACCROCHE}")
    assert accroche >= 2 * taille(page, "body")
    assert taille(page, "h1") <= taille(page, "body")


def test_premier_ecran_sur_ordinateur_accroche_etape_03_et_cartouche(fausse_porte: Page) -> None:
    """design.md §5.3.1 (critique F4) : sur ordinateur, le premier écran montre l'accroche,
    l'étape 03 dans une case voisine et le cartouche « 9,99 € la case — Commander »."""
    page = fausse_porte
    page.set_viewport_size(ORDINATEUR)

    expect(page.get_by_text(ACCROCHE, exact=True)).to_be_in_viewport(ratio=1)
    expect(page.locator("img[src='exemple/etape-03.jpg']")).to_be_in_viewport(ratio=1)
    expect(page.get_by_text("9,99 € la case", exact=True)).to_be_in_viewport(ratio=1)
    expect(page.get_by_role("button", name="Commander", exact=True)).to_be_in_viewport(ratio=1)


ETAPES = [
    "exemple/etape-03.jpg",
    "exemple/etape-05.jpg",
    "exemple/etape-06.jpg",
    "exemple/etape-08.jpg",
]
SOUS_LE_PREMIER_ECRAN = ETAPES[1:]


def test_chaque_etape_mene_a_sa_version_pleine_taille(fausse_porte: Page) -> None:
    """design.md §5.3.2 (critique F6) : chaque image mène à sa version pleine taille."""
    page = fausse_porte
    for fichier in ETAPES:
        lien = page.locator(f"figure a:has(img[src='{fichier}'])")
        expect(lien).to_have_attribute("href", fichier)


def test_etapes_dimensionnees_et_chargees_a_l_approche(fausse_porte: Page) -> None:
    """Critique F16 : chaque image déclare sa taille réelle ; celles qui sont sous le premier écran
    ne se chargent qu'à l'approche."""
    page = fausse_porte
    for fichier in ETAPES:
        image = page.locator(f"img[src='{fichier}']")
        image.scroll_into_view_if_needed()
        reelle = image.evaluate(
            "(img) => img.decode().then(() => [img.naturalWidth, img.naturalHeight])"
        )
        declaree = [int(image.get_attribute("width") or 0), int(image.get_attribute("height") or 0)]
        assert declaree == reelle, fichier
        attendu = "lazy" if fichier in SOUS_LE_PREMIER_ECRAN else None
        assert image.get_attribute("loading") == attendu, fichier


NOTE = (
    "Note : réussie. Construction juste à 8 étapes sur 8, contrôles justes à 4 sur 4, "
    "parties tirées au sort justes à 3 sur 3."
)
CASES_DE_LA_NOTE = ["Construction 8/8", "Contrôles 4/4", "Parties tirées au sort 3/3"]


def suit(page: Page, avant: str, apres: str) -> bool:
    """Vrai si le premier élément de `apres` suit le dernier de `avant` dans le document."""
    return bool(
        page.evaluate(
            """([avant, apres]) => {
                const a = [...document.querySelectorAll(avant)].at(-1);
                const b = document.querySelector(apres);
                return !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING);
            }""",
            [avant, apres],
        )
    )


def test_note_en_trois_cases_cochees_entre_l_exemple_et_le_credit(fausse_porte: Page) -> None:
    """design.md §1.3 et §5.3.2, T3 (critique F9) : la phrase de la note reste, doublée de trois
    cases cochées ; la note suit les étapes, le crédit suit la note."""
    page = fausse_porte
    expect(page.get_by_text(NOTE, exact=True)).to_be_visible()
    cases = page.get_by_role("list", name="Note").get_by_role("listitem")
    expect(cases).to_have_text(CASES_DE_LA_NOTE)
    for i in range(len(CASES_DE_LA_NOTE)):
        expect(cases.nth(i).locator("svg.coche")).to_have_count(1)

    assert suit(page, "figure", ".note")
    assert suit(page, ".note", "ul.controles")
    assert suit(page, "ul.controles", ".credit")


CONSENTEMENT = (
    "J'accepte que mes réponses soient conservées et utilisées "
    "comme l'indique la mention ci-dessous."
)
ECHANGE = "J'accepte un échange de 20 minutes pour parler de mes dessins."
FACULTATIFS = ["D'où venez-vous ?", ECHANGE]
OBLIGATOIRES = ["E-mail", "Case voulue", "Prix accepté", CONSENTEMENT]


def test_champs_facultatifs_signales_sans_changer_leur_libelle(fausse_porte: Page) -> None:
    """design.md §1.6, T2 (critique F12) : les deux champs facultatifs portent, à côté de leur
    libellé inchangé, la mention « facultatif » ; les champs obligatoires ne la portent pas."""
    page = fausse_porte
    page.get_by_role("button", name="Commander", exact=True).click()

    expect(page.get_by_text("facultatif", exact=True)).to_have_count(len(FACULTATIFS))
    for libelle in FACULTATIFS:
        champ = page.get_by_label(libelle, exact=True)
        expect(champ).to_have_accessible_description(re.compile(r"^facultatif\b"))
    for libelle in OBLIGATOIRES:
        champ = page.get_by_label(libelle, exact=True)
        expect(champ).not_to_have_accessible_description(re.compile("facultatif"))


AVEU = "Ce n'est pas encore ouvert, et rien ne vous sera demandé."

DECOUVERT = """(e) => {
    const r = e.getBoundingClientRect();
    const points = [
        [r.left + 2, r.top + 2], [r.right - 2, r.top + 2],
        [r.left + 2, r.bottom - 2], [r.right - 2, r.bottom - 2],
        [(r.left + r.right) / 2, (r.top + r.bottom) / 2],
    ];
    return points.every(([x, y]) => e.contains(document.elementFromPoint(x, y)));
}"""


@pytest.mark.parametrize("ecran", [TELEPHONE, ORDINATEUR], ids=["telephone", "ordinateur"])
def test_aveu_plus_fort_que_le_prix_et_jamais_couvert(
    fausse_porte: Page, ecran: ViewportSize
) -> None:
    """design.md §5.3.4 et §5.4 : au clic, l'aveu a plus de poids que le prix, et le cartouche
    collé en bas de l'écran ne le couvre pas."""
    page = fausse_porte
    page.set_viewport_size(ecran)
    page.get_by_role("button", name="Commander", exact=True).click()

    aveu = page.get_by_text(AVEU, exact=True)
    expect(aveu).to_be_focused()
    assert taille(page, "#aveu") > taille(page, ".prix")
    assert aveu.evaluate(DECOUVERT)


@pytest.mark.parametrize("ecran", [TELEPHONE, ORDINATEUR], ids=["telephone", "ordinateur"])
def test_le_cartouche_ne_cache_pas_le_lien_atteint_au_clavier(
    fausse_porte: Page, ecran: ViewportSize
) -> None:
    """WCAG 2.4.11 : le lien qui reçoit le focus au clavier n'est pas caché par le cartouche collé
    en bas de l'écran, même quand il se trouvait juste derrière lui."""
    page = fausse_porte
    page.set_viewport_size(ecran)
    licence = page.get_by_role("link", name="CC BY 4.0", exact=True)
    lien = page.get_by_role("link", name="Voir l'œuvre d'origine.", exact=True)
    # Le lien posé sous le cartouche, à 20 px du bas de l'écran ; le focus part du lien précédent.
    lien.evaluate("(e) => scrollBy(0, e.getBoundingClientRect().bottom - innerHeight + 20)")
    licence.evaluate("(e) => e.focus({ preventScroll: true })")
    assert not lien.evaluate(DECOUVERT)

    page.keyboard.press("Tab")

    expect(lien).to_be_focused()
    assert lien.evaluate(DECOUVERT)


@pytest.mark.parametrize("ecran", [TELEPHONE, ORDINATEUR], ids=["telephone", "ordinateur"])
def test_aucun_defilement_horizontal(fausse_porte: Page, ecran: ViewportSize) -> None:
    """design.md §5.1 : les guides et les marques de coupe restent dans la feuille ; formulaire
    affiché, rien ne déborde de l'écran en largeur."""
    page = fausse_porte
    page.set_viewport_size(ecran)
    page.get_by_role("button", name="Commander", exact=True).click()

    assert page.evaluate("document.documentElement.scrollWidth") == ecran["width"]


def test_cartouche_entier_a_l_ecran_sur_telephone(fausse_porte: Page) -> None:
    """Cartouche collé en bas de l'écran partout (décision de Grégory du 2026-12-02, M2.4 ; critique
    F8) : sur téléphone aussi, le prix et « Commander » tiennent en entier à l'écran."""
    page = fausse_porte
    page.set_viewport_size(TELEPHONE)

    expect(page.get_by_text("9,99 € la case", exact=True)).to_be_in_viewport(ratio=1)
    commander = page.get_by_role("button", name="Commander", exact=True)
    expect(commander).to_be_in_viewport(ratio=1)
    assert commander.evaluate("(b) => b.getBoundingClientRect().right <= innerWidth")
