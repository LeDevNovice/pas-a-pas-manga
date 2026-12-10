"""Moteur hérité du test Itachi, copié tel quel de docs/cadrage/test-aveugle-itachi/.

Les outils s'importent entre eux à plat (`from moteur import …`) et se lancent depuis un dossier
d'analyse. Pour en préparer un : copier `moteur.py`, `couches.py`, `mesurer.py`, `grille.py`,
`verifier.py`, `composer.py`, `construire.py` et `pretraiter.py` dans `<dossier_analyse>/outils/`,
avec `separations.py`, `pas_a_pas/analyse.py` et `pas_a_pas/pretraitement.py` (les outils les
importent à plat, `from analyse import …`),
la police `DejaVuSans-Bold.ttf` et sa licence `DejaVuSans-Bold.LICENSE`, et `SCHEMA.md` et
`CONSIGNE.md` à sa racine ; puis, dans ce dossier, `python3 outils/<outil>.py …`.

`composer.composer_pas_a_pas` est le cœur pur du pas-à-pas (case en tableau + analyse → étapes et
encre non dessinée) ; `construire.py` n'en est que l'enveloppe qui lit et écrit les fichiers.
"""
