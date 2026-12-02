"""Tests de bout en bout de la fausse porte (lot C1) : promesse, prix, bouton, aveu, formulaire."""

import datetime
import json
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest
from playwright.sync_api import Page, Route, expect

AVEU = "Ce n'est pas encore ouvert, et rien ne vous sera demandé."
CONSENTEMENT = (
    "J'accepte que mes réponses soient conservées et utilisées "
    "comme l'indique la mention ci-dessous."
)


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


def test_commander_annonce_le_formulaire_deplie(fausse_porte: Page) -> None:
    """REQ-21 (critique F18) : « Commander » annonce s'il a déplié l'aveu et le formulaire."""
    page = fausse_porte
    commander = page.get_by_role("button", name="Commander", exact=True)
    expect(commander).to_have_attribute("aria-expanded", "false")
    expect(commander).to_have_attribute("aria-controls", "suite")

    commander.click()

    expect(commander).to_have_attribute("aria-expanded", "true")


def test_au_clic_l_aveu_vient_a_l_ecran_avec_le_focus(fausse_porte: Page) -> None:
    """REQ-21 (critique F1) : sur téléphone, l'aveu vient à l'écran et reçoit le focus."""
    page = fausse_porte
    page.set_viewport_size({"width": 390, "height": 844})

    page.get_by_role("button", name="Commander", exact=True).click()

    aveu = page.get_by_text(AVEU, exact=True)
    expect(aveu).to_be_focused()
    expect(aveu).to_be_in_viewport(ratio=1)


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
        libelles = champ.evaluate("c => [...(c.labels ?? [])].map(l => l.textContent).join(' ')")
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


POINT_ENVOI = "https://forminit.com/f/ezpgk8t716h"
CONFIRMATION = (
    "Merci, votre inscription est enregistrée. Un e-mail vous préviendra si le service ouvre."
)
CONFIRMATION_ECHANGE = (
    "Vous avez accepté un échange de 20 minutes : un e-mail vous proposera un moment."
)


def simuler_service(page: Page, statut: int = 200) -> list[dict[str, Any]]:
    """Simule Forminit (technical.md §5) et note le corps JSON de chaque envoi reçu."""
    recus: list[dict[str, Any]] = []

    def repondre(route: Route) -> None:
        requete = route.request
        assert requete.method == "POST"
        assert requete.headers["content-type"] == "application/json"
        recus.append(json.loads(requete.post_data or ""))
        corps: dict[str, Any]
        if statut == 200:
            corps = {"success": True, "redirectUrl": None, "submission": {}}
        else:
            corps = {"success": False, "error": "FORM_DISABLED", "code": statut, "message": "-"}
        route.fulfill(status=statut, content_type="application/json", body=json.dumps(corps))

    page.route(POINT_ENVOI, repondre)
    return recus


def remplir_inscription_valide(page: Page, prix: str = "5") -> None:
    afficher_formulaire(page)
    page.get_by_label("E-mail", exact=True).fill("dessin@example.org")
    page.get_by_label("Case voulue", exact=True).fill("Itachi sous la pluie")
    page.get_by_label("Prix accepté", exact=True).fill(prix)
    page.get_by_role("radio", name="ChatGPT", exact=True).check()
    page.get_by_label("D'où venez-vous ?", exact=True).fill("un serveur Discord")
    page.get_by_label(CONSENTEMENT, exact=True).check()


def envoyer(page: Page) -> None:
    page.get_by_role("button", name="Envoyer mes précisions", exact=True).click()


def valeurs(envoi: dict[str, Any]) -> dict[str, Any]:
    """Les blocs d'un envoi Forminit (`{"blocks": [{type, name, value}]}`), par nom."""
    return {bloc["name"]: bloc["value"] for bloc in envoi["blocks"]}


def test_canal_du_lien_de_suivi(
    page: Page, adresse_site: str, requetes_sortantes: list[str]
) -> None:
    """REQ-27 / CA-27 : arrivé par `ref=discord-manga`, l'inscription porte ce canal."""
    recus = simuler_service(page)
    page.goto(f"{adresse_site}?campaign=fausse-porte&ref=discord-manga")
    remplir_inscription_valide(page)

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()
    assert len(recus) == 1
    assert valeurs(recus[0])["canal"] == "discord-manga"
    assert requetes_sortantes == []


def test_canal_direct_sans_lien_de_suivi(fausse_porte: Page, requetes_sortantes: list[str]) -> None:
    """REQ-37 / CA-37 : arrivé sans paramètre `ref`, l'inscription porte le canal `direct`."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page)

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()
    assert valeurs(recus[0])["canal"] == "direct"


def test_echange_propose_sans_etre_impose(fausse_porte: Page) -> None:
    """REQ-24 / CA-24 : échange non coché d'avance ; non coché, l'inscription part avec « non »."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page)
    echange = page.get_by_label(
        "J'accepte un échange de 20 minutes pour parler de mes dessins.", exact=True
    )
    expect(echange).not_to_be_checked()

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()
    expect(page.get_by_text(CONFIRMATION_ECHANGE, exact=True)).to_have_count(0)
    envoi = valeurs(recus[0])
    assert envoi["echange_20_min"] == "non"
    assert envoi["consentement"] == "oui"


def test_echange_coche(fausse_porte: Page) -> None:
    """REQ-24 : échange coché, l'inscription part avec « oui » et la confirmation l'annonce."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page)
    page.get_by_label(
        "J'accepte un échange de 20 minutes pour parler de mes dessins.", exact=True
    ).check()

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION_ECHANGE, exact=True)).to_be_visible()
    assert valeurs(recus[0])["echange_20_min"] == "oui"


def test_prix_nombre_libre_en_euros(fausse_porte: Page) -> None:
    """REQ-39 / CA-39 : « 7,50 » part comme 7,50 € ; le champ n'offre aucune liste de choix."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page, prix="7,50")
    prix = page.get_by_label("Prix accepté", exact=True)
    assert prix.evaluate("c => c.tagName") == "INPUT"
    assert prix.get_attribute("list") is None
    expect(page.locator("form select, form datalist")).to_have_count(0)
    expect(prix).to_have_value("7,50")

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()
    assert {"type": "number", "name": "prix_accepte", "value": 7.5} in recus[0]["blocks"]


def test_prix_avec_point_decimal(fausse_porte: Page) -> None:
    """REQ-39 : « 7.50 » vaut aussi 7,50 € (design.md §1.6)."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page, prix="7.50")

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()
    assert valeurs(recus[0])["prix_accepte"] == 7.5


def test_inscription_complete_au_format_forminit(fausse_porte: Page) -> None:
    """REQ-23 / REQ-27 : chaque champ de technical.md §4.3 part une fois, en bloc Forminit."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page)

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()
    assert sorted(recus[0]["blocks"], key=lambda b: b["name"]) == [
        {"type": "radio", "name": "abonnement_ia", "value": "chatgpt"},
        {"type": "text", "name": "canal", "value": "direct"},
        {"type": "text", "name": "case_voulue", "value": "Itachi sous la pluie"},
        {"type": "text", "name": "consentement", "value": "oui"},
        {"type": "text", "name": "echange_20_min", "value": "non"},
        {"type": "email", "name": "email", "value": "dessin@example.org"},
        {"type": "number", "name": "prix_accepte", "value": 5},
        {"type": "text", "name": "provenance", "value": "un serveur Discord"},
    ]


def test_confirmation_remplace_le_formulaire(fausse_porte: Page) -> None:
    """REQ-34 / CA-34 : le service accepte, la confirmation remplace le formulaire, l'aveu reste."""
    page = fausse_porte
    simuler_service(page)
    remplir_inscription_valide(page)

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()
    expect(page.locator("form")).to_be_hidden()
    expect(page.get_by_text(AVEU, exact=True)).to_be_visible()


def test_confirmation_recoit_le_focus(fausse_porte: Page) -> None:
    """REQ-34 (critique F11) : le focus suit la confirmation, qui est annoncée."""
    page = fausse_porte
    simuler_service(page)
    remplir_inscription_valide(page)
    page.get_by_label("J'accepte un échange de 20 minutes pour parler de mes dessins.").check()

    envoyer(page)

    confirmation = page.locator("#confirmation")
    expect(confirmation).to_be_focused()
    expect(confirmation).to_have_text(CONFIRMATION + CONFIRMATION_ECHANGE)


def test_pas_de_confirmation_si_le_service_refuse(fausse_porte: Page) -> None:
    """REQ-34 : un refus du service n'affiche pas la confirmation et laisse le formulaire."""
    page = fausse_porte
    recus = simuler_service(page, statut=403)
    remplir_inscription_valide(page)

    with page.expect_response(POINT_ENVOI):
        envoyer(page)
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")

    assert len(recus) == 1
    expect(page.locator("form")).to_be_visible()
    expect(page.get_by_text(CONFIRMATION, exact=True)).to_have_count(0)


REFUS_CONSENTEMENT = "Cochez la case de consentement pour envoyer vos précisions."
ECHEC = "L'inscription a échoué. Vos réponses sont toujours là : réessayez dans quelques secondes."


def test_envoi_refuse_sans_consentement(fausse_porte: Page, requetes_sortantes: list[str]) -> None:
    """REQ-25 / CA-25 : tout rempli, consentement non coché : refus, aucune requête au service."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page)
    page.get_by_label(CONSENTEMENT, exact=True).uncheck()

    envoyer(page)

    expect(page.get_by_text(REFUS_CONSENTEMENT, exact=True)).to_be_visible()
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")
    assert recus == []
    assert requetes_sortantes == []
    expect(page.locator("form")).to_be_visible()


def test_envoi_refuse_en_nommant_la_precision_manquante(
    fausse_porte: Page, requetes_sortantes: list[str]
) -> None:
    """REQ-26 / CA-26 : tout rempli sauf « Prix accepté » : refus, le message nomme le champ."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page, prix="")

    envoyer(page)

    expect(page.get_by_text("Il manque : Prix accepté.", exact=True)).to_be_visible()
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")
    assert recus == []
    assert requetes_sortantes == []


def test_plusieurs_precisions_manquantes_un_seul_message(
    fausse_porte: Page, requetes_sortantes: list[str]
) -> None:
    """REQ-26 : libellés manquants dans l'ordre du formulaire ; un seul message (design §1.9)."""
    page = fausse_porte
    recus = simuler_service(page)
    afficher_formulaire(page)
    page.get_by_label("Case voulue", exact=True).fill("   ")
    page.get_by_label("Prix accepté", exact=True).fill("5")

    envoyer(page)

    message = page.get_by_role("alert")
    expect(message).to_have_text("Il manque : E-mail, Case voulue, Abonnement payant à une IA.")
    expect(page.get_by_text(REFUS_CONSENTEMENT, exact=True)).to_have_count(0)
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")
    assert recus == []
    assert requetes_sortantes == []


def champs_fautifs(page: Page) -> list[str]:
    """Les noms des champs marqués `aria-invalid="true"`, dans l'ordre du formulaire."""
    noms: list[str] = page.locator("form [aria-invalid=true]").evaluate_all(
        "(champs) => champs.map((c) => c.name)"
    )
    return noms


def test_precisions_manquantes_marquees_focus_sur_la_premiere(fausse_porte: Page) -> None:
    """REQ-26 (critique F10) : précisions manquantes marquées, focus sur la première."""
    page = fausse_porte
    simuler_service(page)
    afficher_formulaire(page)
    page.get_by_label("Case voulue", exact=True).fill("Itachi sous la pluie")
    page.get_by_label(CONSENTEMENT, exact=True).check()

    envoyer(page)

    assert champs_fautifs(page) == [
        "email",
        "prix_accepte",
        "abonnement_ia",
        "abonnement_ia",
        "abonnement_ia",
    ]
    expect(page.get_by_label("E-mail", exact=True)).to_be_focused()


def test_abonnement_seul_manquant_focus_sur_son_premier_choix(fausse_porte: Page) -> None:
    """REQ-26 (critique F10) : l'abonnement manquant reçoit le focus sur son premier choix."""
    page = fausse_porte
    simuler_service(page)
    remplir_inscription_valide(page)
    page.evaluate("() => { document.querySelector('[value=chatgpt]').checked = false; }")

    envoyer(page)

    assert champs_fautifs(page) == ["abonnement_ia", "abonnement_ia", "abonnement_ia"]
    expect(page.get_by_role("radio", name="Claude", exact=True)).to_be_focused()


@pytest.mark.parametrize(
    ("defaut", "fautif", "libelle"),
    [
        ("e-mail mal formé", "email", "E-mail"),
        ("prix non valable", "prix_accepte", "Prix accepté"),
        ("sans consentement", "consentement", CONSENTEMENT),
    ],
)
def test_refus_marque_le_champ_fautif_et_lui_donne_le_focus(
    fausse_porte: Page, defaut: str, fautif: str, libelle: str
) -> None:
    """REQ-25, REQ-26, REQ-39 (critique F10) : le champ refusé est marqué et reçoit le focus."""
    page = fausse_porte
    simuler_service(page)
    remplir_inscription_valide(page)
    if defaut == "e-mail mal formé":
        page.get_by_label("E-mail", exact=True).fill("dessin@")
    elif defaut == "prix non valable":
        page.get_by_label("Prix accepté", exact=True).fill("-3")
    else:
        page.get_by_label(CONSENTEMENT, exact=True).uncheck()

    envoyer(page)

    assert champs_fautifs(page) == [fautif]
    expect(page.get_by_label(libelle, exact=True)).to_be_focused()


def test_champ_corrige_n_est_plus_marque(fausse_porte: Page) -> None:
    """REQ-26 (critique F10) : un champ corrigé perd sa marque au refus suivant."""
    page = fausse_porte
    simuler_service(page)
    remplir_inscription_valide(page, prix="")
    page.get_by_label(CONSENTEMENT, exact=True).uncheck()
    envoyer(page)
    assert champs_fautifs(page) == ["prix_accepte"]

    page.get_by_label("Prix accepté", exact=True).fill("5")
    envoyer(page)

    expect(page.get_by_text(REFUS_CONSENTEMENT, exact=True)).to_be_visible()
    assert champs_fautifs(page) == ["consentement"]


def test_envoi_valide_ne_laisse_aucun_champ_marque(fausse_porte: Page) -> None:
    """REQ-35 (critique F10) : après un refus corrigé, l'échec du service ne marque aucun champ."""
    page = fausse_porte
    simuler_service(page, statut=500)
    remplir_inscription_valide(page)
    page.get_by_label(CONSENTEMENT, exact=True).uncheck()
    envoyer(page)
    assert champs_fautifs(page) == ["consentement"]

    page.get_by_label(CONSENTEMENT, exact=True).check()
    envoyer(page)

    expect(page.get_by_text(ECHEC, exact=True)).to_be_visible()
    assert champs_fautifs(page) == []


def test_precisions_requises_dans_le_html(fausse_porte: Page) -> None:
    """ADR-0005, design §1.9 : `required` reste dans le HTML ; le script remplace les bulles."""
    page = fausse_porte
    for nom in ("email", "case_voulue", "prix_accepte", "abonnement_ia", "consentement"):
        expect(page.locator(f"form [name={nom}]").first).to_have_attribute("required", "")
    expect(page.locator("form")).to_have_attribute("novalidate", "")


def test_envoi_refuse_avec_un_e_mail_mal_forme(
    fausse_porte: Page, requetes_sortantes: list[str]
) -> None:
    """ADR-0005, design §1.9 : une adresse mal formée est refusée par la page, rien ne part."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page)
    page.get_by_label("E-mail", exact=True).fill("dessin@")

    envoyer(page)

    expect(page.get_by_role("alert")).to_have_text("E-mail : cette adresse n'est pas valide.")
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")
    assert recus == []
    assert requetes_sortantes == []


REFUS_PRIX = "Prix accepté : indiquez un nombre positif ou nul, en euros."


def test_envoi_refuse_avec_un_prix_negatif(
    fausse_porte: Page, requetes_sortantes: list[str]
) -> None:
    """REQ-39, décision D13 (design §1.9) : un prix négatif est refusé par la page, rien ne part."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page, prix="-3")

    envoyer(page)

    expect(page.get_by_role("alert")).to_have_text(REFUS_PRIX)
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")
    assert recus == []
    assert requetes_sortantes == []


@pytest.mark.parametrize("prix", ["sept", "7,5,0", "1e3", "Infinity", "0x10"])
def test_envoi_refuse_avec_un_prix_qui_n_est_pas_un_nombre(
    fausse_porte: Page, requetes_sortantes: list[str], prix: str
) -> None:
    """REQ-39 : « nombre libre, en euros » ; ce qui n'est pas un nombre décimal est refusé."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page, prix=prix)

    envoyer(page)

    expect(page.get_by_role("alert")).to_have_text(REFUS_PRIX)
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")
    assert recus == []
    assert requetes_sortantes == []


def test_prix_nul_accepte(fausse_porte: Page) -> None:
    """Décision D13 (design §1.6) : 0 € est une réponse valable, l'inscription part avec 0."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page, prix="0")

    envoyer(page)

    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()
    assert valeurs(recus[0])["prix_accepte"] == 0


def test_prix_refuse_avant_le_consentement(
    fausse_porte: Page, requetes_sortantes: list[str]
) -> None:
    """Design §1.9 : prix non valable et consentement non coché, seul le message du prix."""
    page = fausse_porte
    recus = simuler_service(page)
    remplir_inscription_valide(page, prix="-1")
    page.get_by_label(CONSENTEMENT, exact=True).uncheck()

    envoyer(page)

    expect(page.get_by_role("alert")).to_have_text(REFUS_PRIX)
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")
    assert recus == []


def test_echec_quand_le_service_repond_par_une_erreur(fausse_porte: Page) -> None:
    """REQ-35 / CA-35 : le service répond par une erreur, la page dit que l'inscription a échoué."""
    page = fausse_porte
    recus = simuler_service(page, statut=500)
    remplir_inscription_valide(page)

    envoyer(page)

    expect(page.get_by_role("alert")).to_have_text(ECHEC)
    assert len(recus) == 1
    expect(page.locator("form")).to_be_visible()
    expect(page.get_by_label("Case voulue", exact=True)).to_have_value("Itachi sous la pluie")


def test_echec_quand_le_reseau_coupe_l_envoi(
    fausse_porte: Page, requetes_sortantes: list[str]
) -> None:
    """REQ-35 : l'envoi n'aboutit pas (erreur réseau), la page dit que l'inscription a échoué."""
    page = fausse_porte
    remplir_inscription_valide(page)

    envoyer(page)

    expect(page.get_by_role("alert")).to_have_text(ECHEC)
    assert requetes_sortantes == [POINT_ENVOI]


def test_echec_quand_le_service_ne_repond_pas_en_10_s(
    page: Page, adresse_site: str, requetes_sortantes: list[str]
) -> None:
    """REQ-35 / CA-35 : sans réponse du service en 10 s, la page dit que l'inscription a échoué."""
    page.clock.install(time=datetime.datetime(2027, 1, 4, 9, 0, 0))
    retenues: list[Route] = []

    def retenir(route: Route) -> None:
        retenues.append(route)

    page.route(POINT_ENVOI, retenir)
    page.goto(adresse_site)
    page.clock.pause_at(datetime.datetime(2027, 1, 4, 10, 0, 0))
    remplir_inscription_valide(page)

    with page.expect_request(POINT_ENVOI):
        envoyer(page)
    page.clock.run_for(9_999)
    expect(page.get_by_text(ECHEC, exact=True)).to_have_count(0)
    page.clock.run_for(1)

    expect(page.get_by_role("alert")).to_have_text(ECHEC)
    assert len(retenues) == 1


def test_envoi_en_cours_un_seul_envoi_puis_retour_actif_sur_echec(
    fausse_porte: Page, requetes_sortantes: list[str]
) -> None:
    """Design §2, état « Envoi en cours » ; REQ-35 : champs et bouton inactifs, un seul envoi,
    formulaire de nouveau actif et rempli après l'échec."""
    page = fausse_porte
    retenues: list[Route] = []
    page.route(POINT_ENVOI, lambda route: retenues.append(route))
    remplir_inscription_valide(page)
    formulaire = page.locator("form")
    bouton = formulaire.locator("button[type=submit]")

    with page.expect_request(POINT_ENVOI):
        envoyer(page)

    expect(bouton).to_have_text("Envoi en cours…")
    expect(bouton).to_be_disabled()
    for nom in (
        "email",
        "case_voulue",
        "prix_accepte",
        "provenance",
        "echange_20_min",
        "consentement",
    ):
        expect(formulaire.locator(f"[name={nom}]")).to_be_disabled()
    for choix in formulaire.locator("[name=abonnement_ia]").all():
        expect(choix).to_be_disabled()
    formulaire.evaluate("f => f.requestSubmit()")
    page.evaluate("() => new Promise((fini) => setTimeout(fini, 100))")
    assert len(retenues) == 1

    retenues[0].fulfill(status=500, content_type="application/json", body="{}")

    expect(page.get_by_role("alert")).to_have_text(ECHEC)
    expect(page.get_by_role("button", name="Envoyer mes précisions", exact=True)).to_be_enabled()
    expect(page.get_by_label("Prix accepté", exact=True)).to_be_enabled()
    expect(page.get_by_label("Case voulue", exact=True)).to_have_value("Itachi sous la pluie")
    assert requetes_sortantes == []


ADRESSE_PUBLIEE = "https://fausse-porte.test/"
COMPTEUR_GOATCOUNTER = "https://pas-a-pas-manga.goatcounter.com/count"


def test_visite_comptee_avec_l_adresse_de_la_page(page: Page, visites: list[str]) -> None:
    """REQ-28 / CA-28 : arrivé par `ref=discord-dessin`, la visite part avec l'adresse de page."""
    with page.expect_request(f"{COMPTEUR_GOATCOUNTER}**") as attendue:
        page.goto(f"{ADRESSE_PUBLIEE}?campaign=fausse-porte&ref=discord-dessin")

    parametres = parse_qs(urlsplit(attendue.value.url).query)
    assert parametres["p"] == ["/?campaign=fausse-porte&ref=discord-dessin"]
    assert parametres["q"] == ["?campaign=fausse-porte&ref=discord-dessin"]


def test_aucun_cookie_apres_visite_commande_et_inscription(page: Page, visites: list[str]) -> None:
    """REQ-36 / CA-36 : chargée, « Commander » cliqué, inscription envoyée : aucun cookie."""
    recus = simuler_service(page)
    page.goto(f"{ADRESSE_PUBLIEE}?campaign=fausse-porte&ref=discord-dessin")
    remplir_inscription_valide(page)
    envoyer(page)
    expect(page.get_by_text(CONFIRMATION, exact=True)).to_be_visible()

    assert visites and recus
    assert page.context.cookies() == []
    assert page.evaluate("document.cookie") == ""


MENTION_HEBERGEMENT = (
    "Vos réponses sont stockées par Forminit, "
    "sur des serveurs situés en Irlande (Union européenne)."
)
MENTION_BUT = (
    "Elles servent seulement à vous prévenir de l'ouverture du service "
    "et à vous proposer un échange."
)
MENTION_SUPPRESSION = "Les e-mails seront supprimés au plus tard le 30 juin 2027."


def test_mention_rgpd_nomme_forminit_et_son_hebergement(fausse_porte: Page) -> None:
    """REQ-29 / CA-29 : la mention RGPD nomme Forminit et l'Irlande (UE), relevée en M1.1."""
    page = fausse_porte
    afficher_formulaire(page)

    expect(page.get_by_text(MENTION_HEBERGEMENT, exact=True)).to_be_visible()


def test_mention_rgpd_annonce_le_seul_but_des_reponses(fausse_porte: Page) -> None:
    """REQ-30 / CA-30 : réponses utilisées seulement pour prévenir et proposer un échange."""
    page = fausse_porte
    afficher_formulaire(page)

    expect(page.get_by_text(MENTION_BUT, exact=True)).to_be_visible()


def test_mention_rgpd_annonce_la_suppression_des_e_mails(fausse_porte: Page) -> None:
    """REQ-31 / CA-31 : e-mails supprimés au plus tard le 30 juin 2027."""
    page = fausse_porte
    afficher_formulaire(page)

    expect(page.get_by_text(MENTION_SUPPRESSION, exact=True)).to_be_visible()


def test_mention_rgpd_au_texte_du_design_sous_le_consentement(fausse_porte: Page) -> None:
    """design.md §1.8 : la mention entière, juste sous le consentement, avant le bouton d'envoi."""
    page = fausse_porte
    afficher_formulaire(page)

    textes = page.locator("form").evaluate(
        "(formulaire) => [...formulaire.querySelectorAll('p, label, button')]"
        ".filter((e) => !e.querySelector('p, label, button') && e.offsetParent !== null)"
        ".map((e) => e.textContent.trim().replace(/\\s+/g, ' '))"
    )
    debut = textes.index(CONSENTEMENT)
    assert textes[debut + 1 :] == [
        MENTION_HEBERGEMENT,
        MENTION_BUT,
        MENTION_SUPPRESSION,
        "Responsable des réponses : Grégory Saison. Pour consulter ou supprimer vos réponses, "
        "écrivez à gregory.saison@proton.me.",
        "La mesure d'audience, GoatCounter, hébergée en Finlande et en Allemagne, "
        "ne dépose aucun cookie.",
        "Envoyer mes précisions",
    ]


ETAPES_DE_L_EXEMPLE = [
    ("exemple/etape-03.jpg", "03 Les repères clés"),
    ("exemple/etape-05.jpg", "05 La tête en volume"),
    ("exemple/etape-06.jpg", "06 Le corps en volume"),
    ("exemple/etape-08.jpg", "08 Les yeux fermés et les sourcils"),
]
NOTE_DE_L_EXEMPLE = (
    "Note : réussie. Construction juste à 8 étapes sur 8, contrôles justes à 4 sur 4, "
    "parties tirées au sort justes à 3 sur 3."
)


def test_extrait_de_l_exemple_et_sa_note(fausse_porte: Page) -> None:
    """REQ-20 / CA-20 : la page montre quatre étapes de l'exemple dans l'ordre et sa note."""
    page = fausse_porte
    expect(page.get_by_role("heading", name="Un exemple", exact=True)).to_be_visible()
    expect(
        page.get_by_text(
            "Quelques étapes d'un pas-à-pas fait sur une case de bande dessinée sous licence "
            "libre, d'un style proche du manga.",
            exact=True,
        )
    ).to_be_visible()

    etapes = page.locator("figure")
    expect(etapes).to_have_count(len(ETAPES_DE_L_EXEMPLE))
    for i, (fichier, legende) in enumerate(ETAPES_DE_L_EXEMPLE):
        etape = etapes.nth(i)
        expect(etape.locator("figcaption")).to_have_text(legende)
        image = etape.locator("img")
        expect(image).to_be_visible()
        expect(image).to_have_attribute("src", fichier)
        image.scroll_into_view_if_needed()  # chargement à l'approche
        assert image.evaluate("(img) => img.decode().then(() => img.naturalWidth > 0)")

    expect(page.get_by_text(NOTE_DE_L_EXEMPLE, exact=True)).to_be_visible()


TEXTES_ALTERNATIFS = {
    "exemple/etape-03.jpg": (
        "Étape 03 : à gauche, la case d'origine et ses repères clés en rouge ; "
        "à droite, les mêmes repères seuls sur la feuille."
    ),
    "exemple/etape-05.jpg": (
        "Étape 05 : la tête construite en volume, sur la case et sur la feuille."
    ),
    "exemple/etape-06.jpg": (
        "Étape 06 : le corps construit en volume, sur la case et sur la feuille."
    ),
    "exemple/etape-08.jpg": (
        "Étape 08 : les yeux fermés et les sourcils posés, avec un zoom sur une grille de 1 cm."
    ),
}


def test_textes_alternatifs_des_etapes(fausse_porte: Page) -> None:
    """design.md §1.3, T1 (critique F7) : chaque étape a son texte alternatif."""
    page = fausse_porte
    for fichier, texte in TEXTES_ALTERNATIFS.items():
        expect(page.get_by_role("img", name=texte, exact=True)).to_have_attribute("src", fichier)


LICENCE = "https://creativecommons.org/licenses/by/4.0/deed.fr"
OEUVRE_D_ORIGINE = (
    "https://www.peppercarrot.com/fr/viewer/"
    "sketchbook__2023-07-24_Pepper-feels-sorry_by-David-Revoy.html"
)


def test_credit_de_l_exemple(fausse_porte: Page) -> None:
    """REQ-32 / CA-32 : David Revoy, lien vers la licence CC BY 4.0 et vers l'œuvre, non associé."""
    page = fausse_porte
    credit = page.locator("#exemple")
    expect(
        credit.get_by_text("Dessin d'origine : David Revoy, sous licence CC BY 4.0.", exact=True)
    ).to_be_visible()
    expect(credit.get_by_role("link", name="CC BY 4.0", exact=True)).to_have_attribute(
        "href", LICENCE
    )
    expect(
        credit.get_by_role("link", name="Voir l'œuvre d'origine.", exact=True)
    ).to_have_attribute("href", OEUVRE_D_ORIGINE)
    expect(
        credit.get_by_text(
            "Case réduite à ses traits en noir et blanc et découpée en étapes.", exact=True
        )
    ).to_be_visible()
    expect(
        credit.get_by_text("David Revoy n'est pas associé à ce projet.", exact=True)
    ).to_be_visible()


SERIES = Path(__file__).resolve().parent / "series.txt"
SCRIPT_DE_LA_PAGE = Path(__file__).resolve().parents[2] / "site" / "fausse-porte.js"


def series_de_gregory() -> list[str]:
    """La liste des séries de CA-33 (QP7) : un nom par ligne, `#` pour un commentaire."""
    lignes = (ligne.strip() for ligne in SERIES.read_text(encoding="utf-8").splitlines())
    return [ligne for ligne in lignes if ligne and not ligne.startswith("#")]


ELEMENTS_SVG_NON_FIGURATIFS = frozenset(
    {
        "svg", "g", "defs", "pattern", "symbol", "use",
        "line", "polyline", "rect", "circle",
        "text", "tspan",
    }
)  # fmt: skip


def test_seul_dessin_l_exemple(fausse_porte: Page) -> None:
    """REQ-33 / CA-33 : formulaire affiché, le seul dessin de la page est l'exemple."""
    page = fausse_porte
    afficher_formulaire(page)

    sources = page.locator("img").evaluate_all(
        "(imgs) => imgs.map((img) => img.getAttribute('src'))"
    )
    assert sources == [fichier for fichier, _ in ETAPES_DE_L_EXEMPLE]
    expect(page.locator("canvas, picture, video, object, embed, iframe")).to_have_count(0)
    # Les SVG en ligne sont permis s'ils ne sont faits que de traits, de formes géométriques et de
    # texte (CA-33, 2026-12-02) : ni `path`, ni `image`, ni `foreignObject`, ni lien externe.
    hors_traits = page.evaluate(
        """(permis) => [...document.querySelectorAll('svg *')]
            .map((e) => e.localName)
            .filter((nom) => !permis.includes(nom))""",
        list(ELEMENTS_SVG_NON_FIGURATIFS),
    )
    assert hors_traits == []
    references = page.evaluate(
        """() => [...document.querySelectorAll('svg [href], svg [*|href]')]
            .map((e) => e.getAttribute('href') ?? e.getAttribute('xlink:href'))"""
    )
    assert all(ref.startswith("#") for ref in references), references
    # Ces formes ne disent rien : elles restent muettes pour les lecteurs d'écran.
    parlants = page.locator("svg:not(svg svg):not([aria-hidden='true'])")
    expect(parlants).to_have_count(0)
    fonds = page.evaluate(
        """() => [...document.querySelectorAll('*'), document.documentElement]
            .flatMap((el) => [el, ...['::before', '::after']].map((pseudo) =>
                pseudo === el ? getComputedStyle(el) : getComputedStyle(el, pseudo)))
            .map((style) => style.backgroundImage + style.content)
            .filter((valeur) => valeur.includes('url('))"""
    )
    assert fonds == []


def test_aucun_nom_de_serie_dans_le_texte(fausse_porte: Page) -> None:
    """REQ-33 / CA-33 : ni « Pepper&Carrot » ni série de la liste de Grégory dans le texte."""
    page = fausse_porte
    series = series_de_gregory()
    assert "Pepper&Carrot" in series
    afficher_formulaire(page)

    texte = "\n".join(
        [
            page.title(),
            page.locator("body").inner_text(),
            *page.locator("[alt], [title], [aria-label], [placeholder]").evaluate_all(
                "(els) => els.flatMap((el) => ['alt', 'title', 'aria-label', 'placeholder']"
                ".map((nom) => el.getAttribute(nom) ?? ''))"
            ),
            SCRIPT_DE_LA_PAGE.read_text(encoding="utf-8"),
        ]
    ).casefold()
    trouvees = [serie for serie in series if serie.casefold() in texte]
    assert trouvees == []
