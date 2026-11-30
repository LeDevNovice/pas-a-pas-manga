# AGENTS.md — src

Python 3.14, mypy strict, Ruff (ADR-0003, ADR-0004). Spec : `docs/specs/technical.md` §2–§5.

## Disposition

Un paquet, `pas_a_pas` : `analyse` (lire et valider une analyse ; cadre et échelle px → cm),
`moteur`, `cout`, `stabilite`. Dépendances : `moteur → analyse ← stabilite` ; `cout` indépendant. La
règle d'échelle n'existe que dans `analyse`.

## Conventions

- Cœur pur : les fonctions qui calculent ne lisent ni fichier ni horloge ; les points d'entrée en ligne
  de commande lisent les fichiers, appellent le cœur et écrivent le résultat.
- Erreurs des scripts : message en français sur la sortie d'erreur, code de sortie non nul, aucun
  chiffre partiel sur la sortie standard.
- Noms du code : ceux de `CONTEXT.md`, en `snake_case` français sans accent.
- Tests dans `tests/`, fichiers `test_*.py` ; la première ligne de la docstring de chaque test commence
  par l'identifiant d'exigence qu'il prouve. Aucune case protégée dans les tests.
- Le moteur et les outils hérités du test Itachi sont exemptés du mode strict de mypy par un réglage par
  module, jusqu'à leur typage.
