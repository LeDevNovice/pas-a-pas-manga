# ADR-0008 — Pages de vente, de commande et livrée : statiques, servies par le service sur le nom de domaine

- **Status**: Proposed (2026-12-02) — remplace ADR-0005 à l'ouverture ; page livrée revue le 2026-12-08 (ADR-0014)
- **Date**: 2026-12-02
- **Sources**: `docs/cadrage/appetit-2/03-pitch.md` §3 « Le principe », « Le parcours de l'acheteur »,
  calendrier S8 « Ouverture sur le nom de domaine » ; `docs/cadrage/appetit-2/02-recherche.md`, dernière
  section (« la page web devient obligatoire ») ; ADR-0005 « Revisit if » ; REQ-53, REQ-54, REQ-80 à
  REQ-93, REQ-120 à REQ-143 ; ADR-0014.

## Context

ADR-0005 a fait de la fausse porte une page statique sur GitHub Pages, à revoir quand « la ligne 8 ouvre
un service avec une vraie page de commande ». L'appétit 2 l'ouvre : la page de vente prend la suite de la
fausse porte, la page de commande envoie la case et lance le paiement, la page livrée affiche le
pas-à-pas dont le service a composé les images (ADR-0014, qui remplace ADR-0009). Il faut un service (paiement, analyse) et un nom de domaine. Attributs classés :
exactitude, coût par analyse, coût de réalisation, risque juridique, maintenabilité.

## Decision

Les trois pages restent du HTML, du CSS et du JavaScript sans dépendance ni étape de construction, dans
`site/`, comme ADR-0005. Le service (ADR-0010) les sert lui-même sur le nom de domaine, avec ses routes
d'API sous `/api/` : même origine, donc ni CORS ni second hébergement. Le JavaScript se limite à
l'interface (choix et envoi de la case, cases à cocher, états, affichage des étapes) ; tout calcul
(moteur, contrôle de la couleur) est fait par le service (ADR-0014).

À l'ouverture, l'adresse GitHub Pages de la fausse porte renvoie vers le nom de domaine (question Q13).

## Options rejected

- **Garder GitHub Pages pour les pages et un service à part pour l'API** : deux hébergements, CORS, et le
  lien de commande sur un domaine qui n'est pas celui des CGV ; aucun gain contre le coût de réalisation.
- **Application à étape de construction (Vite, React, Astro)** : une chaîne npm pour trois pages, contre
  ADR-0003 ; rien dans ces pages ne demande un framework.
- **Pages rendues par le service (gabarits côté serveur)** : deux façons de faire une page pour un seul
  gain, l'état initial sans JavaScript (motif revu le 2026-12-08 : la page livrée ne compose plus rien,
  ADR-0014, mais le gain reste mince).

## Consequences

- Plus simple : un seul déploiement, une seule origine, les pages se testent en local comme la fausse
  porte (pytest-playwright).
- Plus difficile : le service porte aussi le contenu statique et son cache ; une panne du service rend
  aussi la page de vente indisponible.

## Revisit if

Le trafic de la page de vente charge l'instance au point de retarder les analyses, ou M1 échoue et la
page livrée reçoit l'encre du service (repli du no-go 1).
