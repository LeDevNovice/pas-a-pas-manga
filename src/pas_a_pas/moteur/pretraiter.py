"""Prétraite la case (une fois) : bulles, masque du texte, trames et composantes (REQ-65).
python3 outils/pretraiter.py  -> pretraitement.json + masque_texte.png

Enveloppe de `pas_a_pas.pretraitement`, copié à plat dans `outils/` sous le nom `pretraitement.py`.
Les boîtes portent leurs bornes comprises, en pixels de la case."""

import dataclasses
import json

import numpy as np
from PIL import Image
from pretraitement import pretraiter  # type: ignore[import-not-found]


def main() -> None:
    case = np.asarray(Image.open("case.jpg").convert("L"))
    resultat = pretraiter(case)
    sortie = {
        "bulles": [dataclasses.asdict(b) for b in resultat.bulles],
        "trames": [dataclasses.asdict(t) for t in resultat.trames],
        "composantes": [
            {**dataclasses.asdict(c.boite), "pixels": c.pixels} for c in resultat.composantes
        ],
    }
    with open("pretraitement.json", "w", encoding="utf-8") as fichier:
        json.dump(sortie, fichier, ensure_ascii=False)
    Image.fromarray(np.where(resultat.masque_texte, 0, 255).astype(np.uint8)).save(
        "masque_texte.png"
    )
    print(
        "pretraitement.json masque_texte.png | bulles",
        len(resultat.bulles),
        "| texte",
        int(resultat.masque_texte.sum()),
        "px | trames",
        len(resultat.trames),
        "| composantes",
        len(resultat.composantes),
    )


if __name__ == "__main__":
    main()
