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
const LIBELLE_ENVOI = "Envoyer mes précisions";
const LIBELLE_ENVOI_EN_COURS = "Envoi en cours…";
const REFUS_EMAIL = "E-mail : cette adresse n'est pas valide.";
const REFUS_PRIX = "Prix accepté : indiquez un nombre positif ou nul, en euros.";
const REFUS_CONSENTEMENT = "Cochez la case de consentement pour envoyer vos précisions.";

const formulaire = document.getElementById("formulaire");
formulaire.elements.canal.value =
  new URLSearchParams(window.location.search).get("ref") || "direct";

// Au clic, l'aveu vient à l'écran avec le focus (REQ-21 ; critique F1, F18).
document.getElementById("commander").addEventListener("click", (evenement) => {
  document.getElementById("suite").hidden = false;
  evenement.currentTarget.setAttribute("aria-expanded", "true");
  document.getElementById("aveu").focus();
});

function bloc(type, name, value) {
  return { type, name, value };
}

// Un nombre décimal positif ou nul, virgule ou point (design.md §1.6 ; REQ-39, décision D13).
const FORME_PRIX = /^\d+(?:[.,]\d+)?$/;

function prixAccepte() {
  return Number(formulaire.elements.prix_accepte.value.trim().replace(",", "."));
}

function prixValable() {
  return FORME_PRIX.test(formulaire.elements.prix_accepte.value.trim());
}

function inscription() {
  const champs = formulaire.elements;
  const ouiNon = (nom) => (champs[nom].checked ? "oui" : "non");
  return {
    blocks: [
      bloc("email", "email", champs.email.value),
      bloc("text", "case_voulue", champs.case_voulue.value),
      bloc("number", "prix_accepte", prixAccepte()),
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
  // Le focus suit la confirmation : il ne se perd pas avec le formulaire (REQ-34 ; critique F11).
  confirmation.focus();
}

function afficherMessage(texte) {
  const message = document.getElementById("message");
  message.textContent = texte;
  message.hidden = false;
}

// Refus par la page (design.md §1.9) : seuls les champs fautifs sont marqués, le premier reçoit le
// focus (REQ-26 ; critique F10). Un groupe de boutons radio est marqué choix par choix.
function effacerMarques() {
  for (const champ of formulaire.querySelectorAll("[aria-invalid]")) {
    champ.removeAttribute("aria-invalid");
  }
}

function refuser(texte, noms) {
  effacerMarques();
  const fautifs = [...formulaire.elements].filter((champ) => noms.includes(champ.name));
  for (const champ of fautifs) {
    champ.setAttribute("aria-invalid", "true");
  }
  afficherMessage(texte);
  fautifs[0].focus();
}

let envoiEnCours = false;

// État « Envoi en cours » (design.md §2) : champs et bouton inactifs, un seul envoi à la fois.
function marquerEnvoiEnCours(actif) {
  envoiEnCours = actif;
  for (const champ of formulaire.elements) {
    champ.disabled = actif;
  }
  formulaire.querySelector("button[type=submit]").textContent = actif
    ? LIBELLE_ENVOI_EN_COURS
    : LIBELLE_ENVOI;
}

formulaire.addEventListener("submit", async (evenement) => {
  evenement.preventDefault();
  if (envoiEnCours) {
    return;
  }
  const manquantes = PRECISIONS.filter(([nom]) => formulaire.elements[nom].value.trim() === "");
  if (manquantes.length > 0) {
    refuser(
      `Il manque : ${manquantes.map(([, libelle]) => libelle).join(", ")}.`,
      manquantes.map(([nom]) => nom),
    );
    return;
  }
  if (formulaire.elements.email.validity.typeMismatch) {
    refuser(REFUS_EMAIL, ["email"]);
    return;
  }
  if (!prixValable()) {
    refuser(REFUS_PRIX, ["prix_accepte"]);
    return;
  }
  if (!formulaire.elements.consentement.checked) {
    refuser(REFUS_CONSENTEMENT, ["consentement"]);
    return;
  }
  effacerMarques();
  marquerEnvoiEnCours(true);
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
  marquerEnvoiEnCours(false);
  afficherMessage(ECHEC);
});

// Mouvement (design.md §5.4) : chaque case de l'exemple et la note s'encrent quand elles paraissent.
// Sans script, ou en mouvement réduit, rien n'est masqué : tout est dessiné d'emblée.
if (
  window.matchMedia("(prefers-reduced-motion: no-preference)").matches &&
  "IntersectionObserver" in window
) {
  let arrivee = true;
  const observateur = new IntersectionObserver(
    (entrees) => {
      for (const entree of entrees) {
        if (entree.isIntersecting) {
          entree.target.classList.toggle("a-l-arrivee", arrivee);
          entree.target.classList.replace("a-encrer", "encree");
          observateur.unobserve(entree.target);
        }
      }
      // Le premier relevé décrit le premier écran : ses cases s'encrent avec l'arrivée.
      arrivee = false;
    },
    { threshold: 0.15 },
  );
  for (const element of document.querySelectorAll(".etape, .controles")) {
    element.classList.add("a-encrer");
    observateur.observe(element);
  }
}
