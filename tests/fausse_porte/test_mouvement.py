"""Mouvement de la fausse porte (design.md §5.4, ligne M2.5) : crayonné bleu, puis encrage."""

from typing import Any

import pytest
from playwright.sync_api import Page, ViewportSize

# Chaque animation en cours ou à venir de la page : sa cible, ses propriétés et son horaire.
ANIMATIONS = """(racine) => document.getAnimations()
    .filter((a) => !racine || racine.contains(a.effect.target))
    .map((a) => ({
        cible: a.effect.target.id || a.effect.target.getAttribute('class')
            || a.effect.target.localName,
        pseudo: a.effect.pseudoElement,
        proprietes: [...new Set(a.effect.getKeyframes().flatMap((k) => Object.keys(k)))]
            .filter((p) => !['offset', 'computedOffset', 'easing', 'composite'].includes(p)),
        debut: a.effect.getComputedTiming().delay,
        fin: a.effect.getComputedTiming().endTime,
    }))"""


def animations(page: Page, selecteur: str | None = None) -> list[dict[str, Any]]:
    racine = page.locator(selecteur).first.element_handle() if selecteur else None
    return list(page.evaluate(ANIMATIONS, racine))


def charger(page: Page, mouvement: str) -> None:
    page.emulate_media(reduced_motion=mouvement)  # type: ignore[arg-type]
    page.reload()


def test_arrivee_guides_traces_puis_encre_en_moins_d_une_seconde_et_demie(
    fausse_porte: Page,
) -> None:
    """design.md §5.4 : à l'arrivée, les guides bleus et le cadre se tracent, puis le texte apparaît
    à l'encre, le tout en moins d'une seconde et demie."""
    page = fausse_porte
    charger(page, "no-preference")

    guides = animations(page, ".trame") + animations(page, ".cadre")
    encre = animations(page, ".case-accroche")
    assert guides != []
    assert encre != []
    assert min(a["debut"] for a in guides) < min(a["debut"] for a in encre)
    assert all(a["fin"] <= 1500 for a in animations(page)), animations(page)


def test_a_l_arrivee_l_accroche_s_encre_avant_l_etape_voisine(fausse_porte: Page) -> None:
    """design.md §5.3.1 et §5.4 : sur ordinateur, l'étape 03 du premier écran ne s'encre qu'une fois
    l'accroche, qui porte la promesse, bien engagée (relecture du mouvement, 2026-12-02)."""
    page = fausse_porte
    page.set_viewport_size(ORDINATEUR)
    charger(page, "no-preference")
    page.wait_for_function(
        "(s) => document.querySelector(s).getAnimations({ subtree: true }).length > 0",
        arg=ETAPE_03,
        timeout=3000,
    )

    accroche = [a for a in animations(page, ".case-accroche") if a["pseudo"] is None]
    etape = [a for a in animations(page, ETAPE_03) if a["pseudo"] != "::before"]
    assert etape != []
    # L'étape attend que l'accroche soit encrée à moitié.
    moitie_accroche = max((a["debut"] + a["fin"]) / 2 for a in accroche)
    assert min(a["debut"] for a in etape) >= moitie_accroche


ORDINATEUR: ViewportSize = {"width": 1440, "height": 900}
TELEPHONE: ViewportSize = {"width": 390, "height": 844}
ETAPE_03 = "figure:has(img[src='exemple/etape-03.jpg'])"
ETAPE_08 = "figure:has(img[src='exemple/etape-08.jpg'])"


def test_case_de_l_exemple_crayonnee_puis_encree_quand_elle_parait(fausse_porte: Page) -> None:
    """design.md §5.4 : au défilement, une case de l'exemple reçoit son guide bleu, puis s'encre ;
    rien ne bouge tant qu'elle n'a pas paru ; finie, elle est entièrement encrée."""
    page = fausse_porte
    page.set_viewport_size(ORDINATEUR)
    charger(page, "no-preference")
    assert animations(page, ETAPE_08) == []

    page.locator(ETAPE_08).scroll_into_view_if_needed()
    page.wait_for_function(
        "(s) => document.querySelector(s).getAnimations({ subtree: true }).length > 0",
        arg=ETAPE_08,
        timeout=3000,
    )

    case = animations(page, ETAPE_08)
    guide = [a for a in case if a["pseudo"] == "::before"]
    encre = [a for a in case if a["pseudo"] != "::before"]
    assert guide != []
    assert encre != []
    assert min(a["debut"] for a in guide) < min(a["debut"] for a in encre)
    page.wait_for_function(
        "(s) => document.querySelector(s).getAnimations({ subtree: true }).length === 0",
        arg=ETAPE_08,
        timeout=3000,
    )
    assert page.locator(f"{ETAPE_08} img").evaluate("(e) => getComputedStyle(e).opacity") == "1"


def test_le_lien_d_une_case_qui_s_encre_garde_son_focus_visible(fausse_porte: Page) -> None:
    """WCAG 2.4.7 : pendant qu'une case s'encre, son lien vers la pleine taille, atteint au clavier,
    reste visible avec son anneau de focus (relecture du mouvement, 2026-12-02)."""
    page = fausse_porte
    page.set_viewport_size(ORDINATEUR)
    charger(page, "no-preference")
    lien = page.locator(f"{ETAPE_08} a")

    lien.focus()
    page.wait_for_function(
        "(s) => document.querySelector(s).getAnimations({ subtree: true }).length > 0",
        arg=ETAPE_08,
        timeout=3000,
    )

    assert not lien.evaluate(RETARDE)


# Une animation sur l'élément lui-même ou un ancêtre retarde sa lecture ; ses pseudo-éléments non.
RETARDE = """(e) => document.getAnimations().some((a) =>
    !a.effect.pseudoElement && a.effect.target.contains(e))"""


@pytest.mark.parametrize("ecran", [TELEPHONE, ORDINATEUR], ids=["telephone", "ordinateur"])
def test_ouverture_de_l_aveu_tracee_sans_retarder_l_aveu_ni_le_bouton(
    fausse_porte: Page, ecran: ViewportSize
) -> None:
    """design.md §5.4 : à l'ouverture, la case de l'aveu se crayonne puis s'encre ; l'aveu se lit
    aussitôt, « Commander » n'attend jamais, le formulaire ne bouge pas."""
    page = fausse_porte
    page.set_viewport_size(ecran)
    charger(page, "no-preference")
    commander = page.get_by_role("button", name="Commander", exact=True)
    assert not commander.evaluate(RETARDE)

    commander.click()

    case = animations(page, ".case-aveu")
    guide = [a for a in case if a["pseudo"] == "::before"]
    encre = [a for a in case if a["pseudo"] == "::after"]
    assert guide != []
    assert encre != []
    assert min(a["debut"] for a in guide) < min(a["debut"] for a in encre)
    aveu = page.locator("#aveu")
    assert not aveu.evaluate(RETARDE)
    assert aveu.evaluate("(e) => getComputedStyle(e).opacity") == "1"
    assert not commander.evaluate(RETARDE)
    assert animations(page, "#formulaire") == []


def parcourir(page: Page) -> list[dict[str, Any]]:
    """Les animations vues à l'arrivée, en descendant jusqu'au bas de la page, puis au clic."""
    vues = animations(page)
    for etape in page.locator("figure, .controles").all():
        etape.scroll_into_view_if_needed()
        page.wait_for_timeout(50)
        vues += animations(page)
    page.get_by_role("button", name="Commander", exact=True).click()
    return vues + animations(page)


PROPRIETES_PERMISES = {"transform", "opacity", "clipPath", "strokeDashoffset"}


def test_mouvement_limite_a_transform_opacity_clip_path_et_traits(fausse_porte: Page) -> None:
    """design.md §5.4 : seulement `transform`, `opacity`, `clip-path` et traits SVG."""
    page = fausse_porte
    charger(page, "no-preference")

    vues = parcourir(page)

    assert vues != []
    hors_permis = [a for a in vues if not set(a["proprietes"]) <= PROPRIETES_PERMISES]
    assert hors_permis == []


# Les éléments affichés de la page qui ne sont pas entièrement dessinés et encrés.
INACHEVES = """() => [...document.querySelectorAll('body *')]
    .filter((e) => !e.closest('[hidden]'))
    .filter((e) => {
        const style = getComputedStyle(e);
        return style.opacity !== '1' || style.clipPath !== 'none'
            || !['0', '0px'].includes(style.strokeDashoffset);
    })
    .map((e) => e.id || e.getAttribute('class') || e.localName)"""

# À l'écran, opaque et non couvert, mesuré sur-le-champ, sans les attentes de Playwright.
DECOUVERT_SANS_ATTENTE = """(e) => {
    const r = e.getBoundingClientRect();
    const dedans = r.top >= 0 && r.left >= 0 && r.bottom <= innerHeight && r.right <= innerWidth;
    const centre = document.elementFromPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2);
    const opaque = [e, ...document.querySelectorAll('*')].filter((a) => a.contains(e))
        .every((a) => getComputedStyle(a).opacity === '1');
    return dedans && e.contains(centre) && opaque;
}"""


@pytest.mark.parametrize("ecran", [TELEPHONE, ORDINATEUR], ids=["telephone", "ordinateur"])
def test_mouvement_reduit_tout_dessine_d_emblee(fausse_porte: Page, ecran: ViewportSize) -> None:
    """design.md §5.4 : avec `prefers-reduced-motion`, tout est dessiné et encré d'emblée ; l'aveu
    et « Commander » sont à l'écran sans la moindre attente."""
    page = fausse_porte
    page.set_viewport_size(ecran)
    charger(page, "reduce")
    commander = page.get_by_role("button", name="Commander", exact=True)
    assert commander.evaluate(DECOUVERT_SANS_ATTENTE)

    assert parcourir(page) == []
    assert page.evaluate(INACHEVES) == []
    assert page.locator("#aveu").evaluate(DECOUVERT_SANS_ATTENTE)
    assert commander.evaluate(DECOUVERT_SANS_ATTENTE)
