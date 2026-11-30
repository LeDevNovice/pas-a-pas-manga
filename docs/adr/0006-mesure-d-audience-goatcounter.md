# ADR-0006 — Mesure d'audience : GoatCounter, canal par paramètre d'URL

- **Status**: Accepted (source : conversation 2026-11-30)
- **Date**: 2026-11-30
- **Sources**: `docs/cadrage/03-pitch.md` §3 P4 et « RGPD » ; `docs/cadrage/02-recherche.md` R10 §4 ;
  https://www.goatcounter.com/help/campaigns ; REQ-27, REQ-28.

## Context

Le dénominateur de P4 est le nombre de visites venues des liens de suivi des communautés de dessin,
mesuré avec GoatCounter, sans cookie ; l'audience de Grégory a son propre lien et se compte à part
(source : pitch §3 P4). Une visite y est un visiteur unique, pas une page vue (source : conversation
2026-11-30). GoatCounter est gratuit pour un usage raisonnable et ne demande pas de bandeau
de consentement (source : R10 §4). Il lit le nom de campagne dans `utm_campaign` ou `campaign`, et la
source dans `utm_source`, `ref`, `src` ou `source` ; sans source, il prend le référent
(source : https://www.goatcounter.com/help/campaigns).

## Decision

GoatCounter, avec des liens de suivi de la forme `?campaign=fausse-porte&ref=<canal>`. Le même `ref`
remplit le champ caché du canal de l'inscription (REQ-27), pour que visites et inscriptions venues d'un
lien de suivi se comptent avec la même clé. Sans `ref`, GoatCounter retient le référent et
l'inscription le canal `direct` (REQ-37) : ces arrivées sortent du calcul de P4.

## Options rejected

- **Aucune mesure, seulement le champ « D'où venez-vous ? »** : pas de dénominateur ; le pitch en fait
  un simple recoupement.
- **Un outil d'audience payant** : contraire au budget de 0 €.
- **Paramètres `utm_*` complets** : trois paramètres là où deux suffisent à GoatCounter.

## Consequences

- Plus simple : une seule clé de canal pour les deux mesures, sur les liens de suivi.
- Plus difficile : un visiteur qui partage l'URL avec son `ref` attribue sa visite au même canal ;
  accepté pour une mesure d'environ 3 semaines.

## Revisit if

GoatCounter change ses conditions de gratuité, ou une communauté interdit les paramètres dans les liens.
