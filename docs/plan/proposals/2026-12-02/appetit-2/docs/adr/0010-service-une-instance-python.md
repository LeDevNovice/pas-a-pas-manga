# ADR-0010 — Service : une petite instance à Paris, un processus Python, SQLite, case en mémoire

- **Status**: Proposed (2026-12-02)
- **Date**: 2026-12-02
- **Sources**: `docs/cadrage/appetit-2/03-pitch.md` §2 (budget, hébergement 0 à 5 €), §3 « Le
  principe » ; `docs/cadrage/appetit-2/02-recherche.md` (Cloudflare Workers, Queues et R2 ; Scaleway
  Serverless Jobs, 400 000 Go-s gratuits par mois ; « durée maximale d'un Scaleway Job » à vérifier) ;
  tarif STARDUST1-S, environ 3,35 € HT par mois avec IPv4 : https://www.scaleway.com/en/pricing/virtual-instances/
  (relevé le 2026-12-02, chiffres contradictoires selon les pages, à revérifier) ; Scaleway Serverless
  Jobs, durée maximale réglable mais non chiffrée dans la documentation relevée :
  https://www.scaleway.com/en/docs/serverless-jobs/concepts/.

## Context

Le service reçoit la case, la garde en mémoire le temps d'une analyse de plusieurs minutes (prétraitement
OpenCV, boucle sur l'API, contrôle par le moteur), puis l'oublie ; il garde les commandes et les analyses
deux ans ; il répond aux événements de Stripe et envoie des e-mails. Il est en Python (même moteur que la
page, ADR-0003). Attributs : exactitude, coût par analyse (non touché par l'hébergement), coût de
réalisation, risque juridique (la case ne doit pas se retrouver dans un stockage durable), maintenabilité.
Contrainte : 0 à 5 € d'hébergement avant la première vente.

## Decision

Une instance de la plus petite gamme à Paris (STARDUST1-S, à défaut DEV1-S si 1 Go de mémoire ne suffit
pas pour une case de 4 000 px), un seul processus Python qui sert les pages et l'API, avec une file
d'analyse en mémoire et un seul ouvrier ; SQLite pour les commandes ; la case dans un dossier en RAM
(`tmpfs`), jamais sur disque. Un serveur frontal (Caddy) pour le TLS. Le cadre web (petite bibliothèque
ASGI) se choisit dans la ligne qui construit le service, avec skill `decide`, versions vérifiées alors.

Au redémarrage, les commandes `en_analyse` ou `en_relecture` dont la case a disparu sont remboursées
(REQ-112, proposé) : la case n'est jamais sur disque.

## Options rejected

- **Scaleway serverless (conteneur pour l'API, Job pour l'analyse, stockage d'objets, base gérée)** :
  quotas gratuits, mais quatre services à assembler, la case doit transiter par un stockage d'objets
  (contre la contrainte « la case ne reste pas sur le service »), et la durée maximale d'un Job reste à
  vérifier ; plus de coût de réalisation pour un volume de quelques commandes.
- **Cloudflare Workers, Queues, R2** : gratuits, mais OpenCV et le moteur Python n'y tournent pas tels
  quels, et une analyse de plusieurs minutes dépasse le modèle d'un Worker ; il faudrait de toute façon
  un second hébergement Python.
- **Le poste de Grégory comme serveur** : gratuit, mais disponibilité et sécurité inacceptables pour un
  service payant ouvert au public.

## Consequences

- Plus simple : un déploiement, une base dans un fichier, aucune file externe ; la case n'existe qu'en
  RAM.
- Plus difficile : une seule analyse à la fois (assez pour un service qui débute, à surveiller) ; un
  redémarrage perd les analyses en cours (remboursées) ; les mises à jour du système et les sauvegardes de
  la base sont à la charge de Grégory ; environ 3,35 € par mois, au-dessus du poste « 0 à 5 € » si
  l'ouverture glisse au-delà d'un mois et demi (question Q15).

## Revisit if

Plus d'une analyse à la fois devient nécessaire pour tenir les 24 h, ou la mémoire de l'instance ne
suffit pas au contrôle d'une case de 4 000 px.
