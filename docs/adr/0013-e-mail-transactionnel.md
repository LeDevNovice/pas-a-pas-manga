# ADR-0013 — E-mail transactionnel : Scaleway Transactional Email

- **Status**: Proposed (2026-12-02)
- **Date**: 2026-12-02
- **Sources**: `docs/cadrage/appetit-2/03-pitch.md` §3 parcours, étape 4 (« e-mail de confirmation
  (support durable) ») ; REQ-107, REQ-120 à REQ-123, REQ-133 ; Scaleway TEM, offre Essential gratuite
  jusqu'à 300 e-mails par mois puis 0,25 € les 1 000 :
  https://www.scaleway.com/en/pricing/managed-services/,
  https://www.scaleway.com/en/docs/transactional-email/faq/ (relevé le 2026-12-02, page validée le
  2025-10-29, à revérifier).

## Context

Le service envoie au plus quatre e-mails par commande, plus un par commande relue ; quelques dizaines par
mois au début. Ils doivent arriver (délivrabilité : domaine authentifié) et rester dans l'UE autant que
possible (confidentialité). Attributs : exactitude (l'e-mail de confirmation est le support durable),
coût de réalisation ; budget : 0 €.

## Decision

Scaleway Transactional Email, sur le nom de domaine (SPF, DKIM, DMARC), appelé par son API depuis le
service ; même fournisseur que l'instance (ADR-0010), donc un compte et une facture.

## Options rejected

- **SMTP de la boîte de Grégory** : gratuit, mais délivrabilité faible et mélange d'une adresse
  personnelle avec le service.
- **Autre service gratuit (Brevo, Resend…)** : comparables, mais un compte de plus et un sous-traitant de
  plus à nommer dans la politique de confidentialité ; offres non vérifiées ici.
- **Laisser Stripe envoyer seul ses reçus** : ne porte ni le lien de la commande ni le renoncement.

## Consequences

- Plus simple : un fournisseur dans l'UE, gratuit à ce volume.
- Plus difficile : réglages DNS du domaine ; un sous-traitant de plus dans le registre CNIL.

## Revisit if

Plus de 300 e-mails par mois, ou des e-mails de confirmation qui n'arrivent pas.
