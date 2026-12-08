# ADR-0009 — Recomposition dans le navigateur avec Pyodide et le moteur Python

- **Status**: Superseded by ADR-0014 (2026-12-08) — porte M1 échouée sur le temps (`docs/plan/checkpoints/R.md`)
- **Date**: 2026-12-02
- **Sources**: `docs/cadrage/appetit-2/03-pitch.md` §3 « Le principe », calendrier S1, « Les portes » M1 ;
  `docs/cadrage/appetit-2/02-recherche.md`, dernière section ; ADR-0003 « Revisit if » ; REQ-50 à REQ-52 ;
  Pyodide sur Anaconda (canal `pyodide`, roues `opencv_python-4.11.0.86-cp314-…-pyemscripten_2026_0_wasm32`
  et `scipy`) : https://anaconda.org/channels/pyodide/packages/opencv-python/files,
  https://anaconda.org/channels/pyodide/packages/scipy/files ; versions de Pyodide 314.0.x de juin 2026
  (https://security.snyk.io/package/npm/pyodide) — **à revérifier dans le `pyodide-lock.json` officiel**,
  les sources relevées le 2026-12-02 étant des miroirs tiers.

## Context

Le pitch fait composer l'encre chez l'acheteur, par « le même moteur (Python dans le navigateur,
Pyodide) », avec des écrans identiques au pixel près (M1). Le moteur dépend de NumPy, OpenCV, SciPy et
Pillow (ADR-0003). Attributs : l'exactitude d'abord (identité au pixel), puis le coût de réalisation.

## Decision

La page livrée charge Pyodide, puis une roue du paquet `pas_a_pas` limitée à `analyse`, `moteur` et
`empreinte`, servie par le service avec les pages. Le moteur reçoit la case (lue dans l'IndexedDB) et
l'analyse, et rend des images d'étape que la page affiche. La version de Pyodide est épinglée ; ses
paquets (NumPy, OpenCV, SciPy, Pillow) sont pris dans sa distribution. M1 compare ces images à celles du
moteur natif (CA-50) et mesure le temps sur le téléphone de référence (CA-52).

Le cœur du moteur ne lit ni n'écrit de fichier, pour tourner tel quel dans Pyodide.

## Options rejected

- **Réécrire le moteur en JavaScript** (canvas, OpenCV.js) : deux moteurs à garder identiques au pixel,
  contre l'exactitude ; des jours de réécriture contre le coût de réalisation.
- **Encre livrée par le service** : le plus simple, mais la reproduction faite par un tiers payé
  (Wizzgo, VCAST) ; c'est le repli décidé d'avance si M1 échoue, pas le choix de départ.
- **Construction seule, sans encre** : risque le plus faible, mais un autre produit que celui que veut
  Grégory (recherche, conclusion).

## Consequences

- Plus simple : un seul moteur, testé une fois ; la page imprimée depuis le navigateur ne passe jamais
  par le service.
- Plus difficile : le premier chargement télécharge Pyodide et ses paquets (plusieurs Mo) ; le temps sur
  téléphone et la mémoire pour une case de 4 000 px ne sont pas connus (H26) ; une différence de version
  d'OpenCV entre Pyodide et le poste peut casser l'identité au pixel, d'où des versions épinglées des
  deux côtés.

## Revisit if

M1 échoue (identité ou temps) : le repli s'applique et une nouvelle ADR décrit l'encre livrée par le
service ; ou une version de Pyodide retire un paquet dont le moteur dépend.
