"use strict";

const POINT_ENVOI = "https://forminit.com/f/ezpgk8t716h";
const DELAI_ENVOI_MS = 10_000;
const CONFIRMATION =
  "Merci, votre inscription est enregistrée. Un e-mail vous préviendra si le service ouvre.";
const CONFIRMATION_ECHANGE =
  "Vous avez accepté un échange de 20 minutes : un e-mail vous proposera un moment.";
const PRECISIONS = [
  ["email", "E-mail"],
  ["case_voulue", "Case voulue"],
  ["prix_accepte", "Prix accepté"],
  ["abonnement_ia", "Abonnement payant à une IA"],
];
const ECHEC =
  "L'inscription a échoué. Vos réponses sont toujours là : réessayez dans quelques secondes.";
const REFUS_EMAIL = "E-mail : cette adresse n'est pas valide.";
const REFUS_CONSENTEMENT = "Cochez la case de consentement pour envoyer vos précisions.";

const formulaire = document.getElementById("formulaire");
formulaire.elements.canal.value =
  new URLSearchParams(window.location.search).get("ref") || "direct";

document.getElementById("commander").addEventListener("click", () => {
  document.getElementById("suite").hidden = false;
});

function bloc(type, name, value) {
  return { type, name, value };
}

function inscription() {
  const champs = formulaire.elements;
  const ouiNon = (nom) => (champs[nom].checked ? "oui" : "non");
  return {
    blocks: [
      bloc("email", "email", champs.email.value),
      bloc("text", "case_voulue", champs.case_voulue.value),
      bloc("number", "prix_accepte", Number(champs.prix_accepte.value.replace(",", "."))),
      bloc("radio", "abonnement_ia", champs.abonnement_ia.value),
      bloc("text", "provenance", champs.provenance.value),
      bloc("text", "echange_20_min", ouiNon("echange_20_min")),
      bloc("text", "canal", champs.canal.value),
      bloc("text", "consentement", ouiNon("consentement")),
    ],
  };
}

function confirmer(echange) {
  const confirmation = document.getElementById("confirmation");
  const messages = echange ? [CONFIRMATION, CONFIRMATION_ECHANGE] : [CONFIRMATION];
  for (const texte of messages) {
    const p = document.createElement("p");
    p.textContent = texte;
    confirmation.append(p);
  }
  formulaire.hidden = true;
  confirmation.hidden = false;
}

function afficherMessage(texte) {
  const message = document.getElementById("message");
  message.textContent = texte;
  message.hidden = false;
}

formulaire.addEventListener("submit", async (evenement) => {
  evenement.preventDefault();
  const manquantes = PRECISIONS.filter(([nom]) => formulaire.elements[nom].value.trim() === "");
  if (manquantes.length > 0) {
    afficherMessage(`Il manque : ${manquantes.map(([, libelle]) => libelle).join(", ")}.`);
    return;
  }
  if (formulaire.elements.email.validity.typeMismatch) {
    afficherMessage(REFUS_EMAIL);
    return;
  }
  if (!formulaire.elements.consentement.checked) {
    afficherMessage(REFUS_CONSENTEMENT);
    return;
  }
  const abandon = new AbortController();
  const delai = setTimeout(() => abandon.abort(), DELAI_ENVOI_MS);
  try {
    const reponse = await fetch(POINT_ENVOI, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(inscription()),
      signal: abandon.signal,
    });
    if (reponse.ok) {
      confirmer(formulaire.elements.echange_20_min.checked);
      return;
    }
  } catch {
    // Erreur réseau ou délai dépassé : même message qu'un refus du service (REQ-35).
  } finally {
    clearTimeout(delai);
  }
  afficherMessage(ECHEC);
});
