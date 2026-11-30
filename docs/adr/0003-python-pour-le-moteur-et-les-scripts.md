# ADR-0003 — Python pour le moteur et les scripts, retrait du profil TypeScript

- **Status**: Accepted (source : conversation 2026-11-30)
- **Date**: 2026-11-30
- **Sources**: `docs/specs/technical.md` §1–§2 ; `docs/cadrage/test-aveugle-itachi/outils/` ;
  `docs/cadrage/02-recherche.md` R10 §1 et §7 ; ADR-0004 du modèle craft-harness
  (https://github.com/LeDevNovice/craft-harness, `docs/adr/0004-language-agnostic-core-in-zero-dependency-node.md`) ;
  conversation 2026-11-30 (Grégory délègue ce choix à l'agent, « le plus à l'état de l'art du software
  craftsmanship et le plus conforme au projet »).

## Context

- Le moteur existe en Python (NumPy, OpenCV, SciPy, Pillow) : `moteur.py`, `construire.py`,
  `couches.py`, `verifier.py`, `mesurer.py`, `grille.py`. B1 le modifie, en 5 h.
- L'IA qui analyse appelle ces outils Python depuis le dossier d'analyse (`docs/cadrage/test-aveugle-itachi/PRINCIPES.md` règle 5).
- B5 a besoin de la même règle d'échelle (px → cm) que le moteur.
- Les suites possibles restent en Python : le kit chargé comme skill dans l'appli Claude, où
  l'environnement installe des paquets PyPI (R10 §1) ; la composition dans le navigateur par Pyodide
  avec le moteur Python (R10 §7, H26).
- Le dépôt a été généré avec le profil TypeScript de craft-harness, mais `src/` ne contient qu'un test
  de fumée. Le cœur du harnais est indépendant du langage, et le modèle préconfigure la détection des
  tests Python pour le profil `none`.
- Attributs classés (source : conversation 2026-11-30) : exactitude, puis coût de réalisation, maintenabilité, réversibilité.

## Decision

Le moteur, le script de coût et le script de stabilité sont écrits en Python, avec leurs tests. La
fausse porte reste du HTML, du CSS et un peu de JavaScript sans outillage (ADR-0005). Le profil
TypeScript est retiré du dépôt pour l'appétit 1 ; Node reste installé pour le harnais.

Changements que Grégory fait dans ses fichiers (source : conversation 2026-11-30) :

- `harness.config.json` :
  - `tests.dirs` : `["src", "tests"]` ;
  - `tests.filePattern` : `(^|/)test_[^/]*\.py$` ;
  - `tests.titlePattern` : la première ligne de la docstring d'un test pytest, en groupe 2 comme le
    harnais l'attend, soit en JSON `"def (test_\\w+)\\([^)]*\\)[^:]*:\\s*\"\"\"([^\\n]*)"` (essayé sous
    Node 22 le 2026-11-30 sur des tests à une ligne, à plusieurs lignes et paramétrés) ;
  - `tests.skipPatterns` : ceux de pytest du modèle (`@pytest\.mark\.(skip|xfail)`, `pytest\.skip\(`) ;
  - `commands.check` et `commands.precommit` : les commandes d'ADR-0004 ;
  - `thresholds.files` : ajouter `pyproject.toml`, retirer les fichiers TypeScript.
- Supprimer `package.json` (garder les scripts du harnais), `pnpm-lock.yaml`, `pnpm-workspace.yaml`,
  `tsconfig*.json`, `vitest.config.ts`, `.oxlintrc.json`, `.prettier*`, `.dependency-cruiser.cjs`,
  `src/index.ts`, `src/smoke.test.ts` ; réécrire `src/AGENTS.md` pour Python.
- CI : installer uv et Python, puis `node scripts/harness/verify.mjs --ci`.

## Options rejected

- **Garder le profil TypeScript à côté de Python** : deux chaînes d'outils à garder vertes pour un
  `src/` vide côté TypeScript ; rien dans l'appétit 1 n'est écrit en TypeScript.
- **Mixte : moteur en Python, scripts A4 et B5 en TypeScript** : la règle d'échelle serait écrite deux
  fois ; deux lanceurs de tests ; les tests du moteur en Python ne seraient pas vus par la vérification
  des exigences sans changer le harnais de toute façon.
- **Tout en TypeScript** : réécrire le moteur avant B1 dépasse ses 5 h et éloigne du kit et de Pyodide.

## Consequences

- Plus simple : un langage, un lanceur de tests, une seule règle d'échelle ; le moteur se teste là où il vit.
- Plus difficile : la vérification des exigences repose sur une expression régulière de docstring,
  moins stricte qu'un titre de test ; le harnais (Node) et les outils (Python) sont deux installations.
- Le dépôt quitte le profil choisi à sa génération ; le passage se fait en un commit de Grégory.

## Revisit if

L'appétit 2 construit un service web en TypeScript, ou la composition dans le navigateur (H26) passe à
un moteur JavaScript.
