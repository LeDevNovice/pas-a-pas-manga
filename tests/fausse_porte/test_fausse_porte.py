"""Tests de bout en bout de la fausse porte (lot C1) : promesse, prix, bouton, aveu, formulaire."""

from playwright.sync_api import Page, expect

AVEU = "Ce n'est pas encore ouvert, et rien ne vous sera demandé."


def test_aveu_avant_le_formulaire_au_clic(fausse_porte: Page) -> None:
    """REQ-21 / CA-21 : au clic sur « Commander », l'aveu apparaît, puis le formulaire après lui."""
    page = fausse_porte
    aveu = page.get_by_text(AVEU, exact=True)
    formulaire = page.locator("form")
    expect(aveu).to_be_hidden()
    expect(formulaire).to_be_hidden()

    page.get_by_role("button", name="Commander", exact=True).click()

    expect(aveu).to_be_visible()
    expect(formulaire).to_be_visible()
    apres = aveu.evaluate(
        "(aveu) => !!(aveu.compareDocumentPosition(document.querySelector('form'))"
        " & Node.DOCUMENT_POSITION_FOLLOWING)"
    )
    assert apres


def afficher_formulaire(page: Page) -> None:
    page.get_by_role("button", name="Commander", exact=True).click()
    expect(page.locator("form")).to_be_visible()


def test_page_chargee_prix_et_bouton(fausse_porte: Page) -> None:
    """REQ-20 : la page chargée montre la promesse, le prix de 9,99 € la case et « Commander »."""
    page = fausse_porte
    expect(page).to_have_title("Pas-à-pas manga")
    expect(
        page.get_by_text(
            "Choisissez une case de manga. Recevez son pas-à-pas pour la redessiner au crayon, "
            "de la construction aux aplats.",
            exact=True,
        )
    ).to_be_visible()
    expect(page.get_by_text("9,99 € la case", exact=True)).to_be_visible()
    expect(page.get_by_role("button", name="Commander", exact=True)).to_be_visible()


def test_champs_du_formulaire(fausse_porte: Page) -> None:
    """REQ-23 / CA-23 : le formulaire demande les cinq champs, choix d'abonnement non cochés."""
    page = fausse_porte
    afficher_formulaire(page)

    for libelle in ("E-mail", "Case voulue", "Prix accepté", "D'où venez-vous ?"):
        expect(page.get_by_label(libelle, exact=True)).to_be_visible()
    expect(page.get_by_label("E-mail", exact=True)).to_have_attribute("type", "email")

    abonnement = page.get_by_role("group", name="Abonnement payant à une IA", exact=True)
    choix = abonnement.get_by_role("radio")
    expect(choix).to_have_count(3)
    for libelle in ("Claude", "ChatGPT", "Aucun"):
        expect(abonnement.get_by_role("radio", name=libelle, exact=True)).not_to_be_checked()


def test_aucune_donnee_de_paiement(fausse_porte: Page, requetes_sortantes: list[str]) -> None:
    """REQ-22 / CA-22 : aucun champ de paiement, aucune requête vers un prestataire de paiement."""
    page = fausse_porte
    afficher_formulaire(page)

    champs = page.locator("input, select, textarea")
    assert champs.count() > 0
    for i in range(champs.count()):
        champ = champs.nth(i)
        autocomplete = champ.get_attribute("autocomplete") or ""
        assert not autocomplete.startswith("cc-"), autocomplete
        libelles = champ.evaluate("c => [...c.labels].map(l => l.textContent).join(' ')")
        attributs = [champ.get_attribute("name") or "", champ.get_attribute("id") or ""]
        description = " ".join([*attributs, libelles]).lower()
        for mot in ("carte", "card", "iban", "bic", "cvc", "cvv", "expiration", "paiement"):
            assert mot not in description, description
    assert requetes_sortantes == []


def test_page_en_francais_seulement(fausse_porte: Page) -> None:
    """REQ-38 / CA-38 : langue déclarée `fr`, aucun lien ni bouton vers une autre langue."""
    page = fausse_porte
    afficher_formulaire(page)

    assert page.evaluate("document.documentElement.lang") == "fr"
    autres_langues = page.locator("[lang]:not([lang='fr']), [hreflang]")
    expect(autres_langues).to_have_count(0)
    noms = page.locator("a, button").all_inner_texts()
    for nom in noms:
        assert nom.strip().lower() not in {"en", "english", "anglais", "es", "español", "de"}, nom
