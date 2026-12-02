# ADR-0012 — Paiement : Stripe Checkout en direct, renoncement recueilli sur notre page

- **Status**: Proposed (2026-12-02)
- **Date**: 2026-12-02
- **Sources**: `docs/cadrage/appetit-2/03-pitch.md` §3 « L'offre » (Stripe Checkout en direct, ~0,40 €) ;
  `docs/cadrage/appetit-2/02-recherche.md` (1,5 % + 0,25 € ; MoR deux à quatre fois plus chers ; Lemon
  Squeezy fermé ; « le champ de consentement de Stripe Checkout (`consent_collection` ou champ
  personnalisé) » à vérifier) ; Stripe, `consent_collection.terms_of_service = required` et
  `custom_text.terms_of_service_acceptance` : https://docs.stripe.com/payments/checkout/customization/policies,
  https://docs.stripe.com/api/checkout/sessions/create (relevé le 2026-12-02 ; aucun champ personnalisé de
  type case à cocher trouvé) ; REQ-84 à REQ-92, REQ-103 à REQ-105.

## Context

Une commande à 9,99 € doit être payée, liée à sa case, puis remboursée en cas d'échec. Le renoncement au
droit de rétractation doit être exprès, sur une case non pré-cochée, avant l'exécution, et repris sur
support durable. Attributs : exactitude (pas de commande analysée sans paiement ni sans accord exprès),
coût de réalisation.

## Decision

Une session Stripe Checkout hébergée par commande, créée par le service : 9,99 €, numéro de commande en
`client_reference_id`, CGV par `consent_collection.terms_of_service = required`. Les trois attestations et
la case de renoncement sont sur notre page de commande, avant la création de la session ; leur texte et
leur heure sont gardés dans la commande et repris dans l'e-mail de confirmation. Le service écoute
`checkout.session.completed` et `checkout.session.expired` (signature vérifiée) et rembourse par l'API
Refunds. Mode test jusqu'au SIRET.

## Options rejected

- **Payment Links** : pas de session par commande créée par le service ; lier la case et la commande
  passe par un paramètre d'URL, plus fragile.
- **Renoncement par la case CGV de Checkout, au texte modifié** : un seul accord pour deux objets (CGV et
  renoncement), donc pas exprès ; non garanti comme preuve selon une source tierce.
- **Marchand de référence (Stripe Managed Payments, Creem)** : deux à quatre fois plus cher, ne retire
  que l'OSS, inutile sous 10 000 € (recherche).
- **Stripe Elements intégré à la page** : plus de code et d'exposition PCI pour aucun gain.

## Consequences

- Plus simple : Stripe porte la page de paiement, l'e-mail du client et les reçus.
- Plus difficile : chaque remboursement perd les frais (~0,40 €) ; l'expiration minimale d'une session
  (à vérifier) fixe combien de temps une case non payée peut rester en mémoire (REQ-92).

## Revisit if

Les ventes vers d'autres pays de l'UE approchent 10 000 € HT, ou Stripe propose une case à cocher
personnalisée dans Checkout.
