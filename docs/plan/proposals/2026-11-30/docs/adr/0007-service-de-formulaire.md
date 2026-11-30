# ADR-0007 — Service de formulaire de la fausse porte

- **Status**: Accepted (source : conversation 2026-11-30) — offre et hébergement à revérifier en A2 (semaine 1)
- **Date**: 2026-11-30
- **Sources**: `docs/cadrage/03-pitch.md` §2 A2 et §3 « La fausse porte » ; REQ-29, REQ-34, REQ-35 ;
  liens ci-dessous, relevés le 2026-11-30 et à revérifier en A2.

## Context

La page est statique : les réponses sont stockées chez un service de formulaire gratuit, nommé dans la
mention RGPD avec son lieu d'hébergement, choisi en A2 (source : pitch §3). Son offre gratuite doit
suffire pour quelques dizaines de réponses (`[hypothèse]` du pitch). ADR-0005 demande un point d'envoi
appelable en `fetch` depuis la page. Critères proposés, dans l'ordre : réponses hébergées dans l'UE
(RGPD), point d'envoi HTML ou API, offre gratuite suffisante, suppression des réponses possible.

## Options (à vérifier en A2)

| Service | Hébergement annoncé | Point d'envoi depuis la page | Offre gratuite annoncée |
|---|---|---|---|
| Forminit | AWS Irlande (UE), DPA inclus | Oui | À vérifier |
| Tally | Stockage UE | Non : formulaire hébergé à intégrer, pas de point d'envoi HTML | Oui, avec la marque Tally |
| Formspree | AWS États-Unis | Oui | 50 réponses par mois |
| Web3Forms | États-Unis (US-East) | Oui | 250 réponses par mois |

Sources : https://forminit.com/blog/form-backend-for-static-sites/ (comparatif écrit par Forminit) ;
https://dev.to/allenarduino/tally-alternatives-in-2026-for-developers-who-need-a-form-backend-not-just-a-builder-3955 ;
https://www.jotform.com/blog/formspree-alternative/ ; https://merginit.com/blog/24062026-free-form-backend-services-comparison.

## Decision

**Forminit**, hébergé chez AWS en Irlande (UE), avec un point d'envoi appelable depuis la page. Son
offre gratuite, relevée le 2026-11-30, donne 100 réponses par mois sur 1 formulaire, sans carte
bancaire (source : https://forminit.com/pricing/), ce qui couvre quelques dizaines de réponses. A2
revérifie l'offre et le lieu d'hébergement avant d'écrire la mention RGPD (source : conversation
2026-11-30).

## Options rejected

- **Tally** : pas de point d'envoi HTML ; le formulaire hébergé ne sait ni joindre le canal (REQ-27) ni
  afficher l'échec sur la page (REQ-35).
- **Formspree** et **Web3Forms** : réponses hébergées aux États-Unis ; la mention RGPD devrait annoncer
  un transfert hors de l'UE.

## Consequences

Le nom et le lieu d'hébergement retenus entrent dans la mention RGPD (REQ-29) et dans la configuration
de la page ; le format exact de l'envoi suit la documentation du service.

## Revisit if

A2 trouve une offre gratuite ou un hébergement différents de ce relevé, ou le service les change pendant la mesure.
