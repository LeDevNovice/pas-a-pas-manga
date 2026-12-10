# Consigne de l'analyse

Tu analyses `case.jpg` et tu écris `analyse.json`, au format décrit dans `SCHEMA.md`, en suivant
`PRINCIPES.md`. Le pas-à-pas doit dessiner toute la case, pas seulement le personnage principal.

1. **Prétraite la case, avant tout le reste** : `python3 outils/pretraiter.py`. L'outil écrit
   `pretraitement.json` (les bulles, les trames et les composantes de la case, en pixels de la case,
   bornes comprises) et `masque_texte.png` (le texte des bulles, en noir). Pars de ces relevés pour
   trouver les éléments.
2. **Déclare tous les éléments de la case** dans `elements` : les autres personnages, les bulles, leur
   texte, les onomatopées, le décor, les trames et les effets. Chaque élément a son `id`, son `type`,
   son `titre` et ses `polygones`.
3. **Place chaque élément dans `sequence_croquis`**, à l'endroit où il se dessine. Un élément absent de
   la séquence fait refuser l'analyse. Ordre conseillé, du global au local, chaque élément ancré sur
   ce qui est déjà posé (`PRINCIPES.md`, règles 1 et 3) : les parties du personnage principal, puis les
   autres personnages, puis chaque bulle suivie de son texte, les onomatopées, le décor, et enfin les
   trames et les effets. Adapte-le à la case : ce qui coupe le trait d'un autre élément passe avant lui
   (une bulle qui cache un visage se dessine avant lui).
4. **Des zones grossières** : un polygone entoure l'élément de loin, en quelques points. Jamais un
   masque au pixel près du trait, jamais d'image. Quand deux zones se chevauchent, le pixel va au
   premier élément de la liste : déclare un texte avant sa bulle.
5. **Vérifie** avec `python3 outils/verifier.py` : « encre du personnage non couverte » doit valoir
   0 px. Avec `elements`, ce nombre porte sur toute l'encre du cadre, et `a_omettre` n'en retire rien.
