"""Moteur hérité du test Itachi, copié tel quel de docs/cadrage/test-aveugle-itachi/.

Les outils s'importent entre eux à plat (`from moteur import …`) et se lancent depuis un dossier
d'analyse. Pour en préparer un : copier `moteur.py`, `couches.py`, `mesurer.py`, `grille.py`,
`verifier.py` et `construire.py` dans `<dossier_analyse>/outils/`, avec `separations.py` et
`pas_a_pas/analyse.py` (le moteur les importe à plat, `from analyse import …`), et `SCHEMA.md` à sa
racine ; puis, dans ce dossier, `python3 outils/<outil>.py …`.
"""
