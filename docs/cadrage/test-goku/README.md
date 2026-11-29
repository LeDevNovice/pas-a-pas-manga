# Test — pas-à-pas fait à la main sur la case de Goku (H5, H12, H13)

- **Date** : 2026-11-28
- **Case** : `exemples/02-dbz-goku-ssj-freeza.jpg` (Goku Super Saiyan, « Freeza… it's over »)
- **Livrable** : `pas-a-pas-goku-ssj.html`, une page autonome de 13 étapes dont 3 contrôles, avec des images cumulatives (côté modèle et côté feuille).
- **Objectif du test** : vérifier si Grégory réussit cette case en suivant ce pas-à-pas, crayon en main. Ça teste H5 (le pas-à-pas fait réussir), H12 (une couche 2D mesurée suffit pour la justesse) et H13 (les contrôles comptent).

## Comment il a été fait (et ce qu'une appli devrait automatiser)

| Partie | Comment | Automatisable ? |
|---|---|---|
| Cadre et tiers | Calcul à partir des proportions de l'image (cadre de 18 × 27,5 cm) | Oui, trivial |
| Repères A à K, contrôles | Points relevés **à la main** sur l'image agrandie avec une grille, convertis en cm, rapports et alignements vérifiés par calcul | Partiellement : la pose sur illustration (points du squelette) et la détection du visage peuvent proposer les points ; il faut une validation |
| Masses, construction 3D (crâne, croix, cylindres, boîtes) | Placées **à la main**, puis vérifiées en surimpression sur l'original et corrigées après vérification (bras, sourcils, cage thoracique, valeurs des contrôles) | C'est le plus difficile : c'est le cœur de H3 |
| Formes principales, trait, aplats, hachures | **Calculés** depuis l'original : séparation des aplats (ouverture morphologique), du trait (composantes longues), des hachures (composantes courtes), contours des aplats, zones d'effets exclues | Oui, déjà automatique, pour une case propre en noir et blanc |
| Visage, effets, texte à omettre | Zones rectangulaires définies à la main | Oui : détection du texte et du visage |

Vérification : la recomposition finale (étape 13) reproduit l'original moins le texte, donc aucune partie du dessin n'est perdue entre les couches.

## Constat technique `[hypothèse]`

Sur une case de manga propre, **la seconde moitié du pas-à-pas (du trait aux hachures) se calcule sans IA générative et sans rien inventer**. Ce qui demande de l'intelligence, c'est la première moitié : choisir les repères, les masses, et une construction 3D qui colle à la case. Ça confirme que le vrai risque technique est H3, et que H4 (la fidélité des étapes) est en bonne partie réglée par ce découpage.

## Décision de Grégory `[dit 2026-11-28]`

> Personnellement je m'en fiche de savoir le faire sans modèle ; j'aime justement ce dessin avec modèle. Mon but, c'est pas d'apprendre à faire ça sans modèle, c'est de pouvoir avoir le meilleur plan d'implémentation de chaque modèle pour que je m'amuse à les dessiner, et c'est ce que je souhaite pour cette application.

→ Guidage maximal, sans retrait progressif. L'appli sert à **réussir chaque modèle**, pas à rendre autonome.

## Résultat du test

À remplir après que Grégory a dessiné : étape où il a décroché, contrôles utiles ou inutiles, temps total, satisfaction du résultat, ce qui manquait.
