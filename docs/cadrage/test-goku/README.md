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

---

## Version 2 — découpage fin (2026-11-30)

- **Demande** `[dit 2026-11-30]` : refaire Goku avec la même minutie, dans une version plus complète et détaillée, avec la même philosophie. À partir de l'étape 8, la v1 allait trop vite : formes, visage et trait étaient regroupés en trois étapes.
- **Livrable** : `pas-a-pas-goku-ssj-v2.html`, 33 écrans (00 à 32) dont 5 contrôles. Code relançable dans `code-v2/`.
- **Ce qui ne change pas** : la construction des étapes 00 à 07 (cadre, masses, repères A à K, volumes, contrôles 1 et 2).
- **Ce qui change** :
  - 18 étapes de croquis HB, une par partie, dans cet ordre :
    - le visage : œil et sourcil → nez → bouche → joue et mâchoire → oreille ;
    - **contrôle 3** sur le visage ;
    - les cheveux : front → gauche → sommet et droite ;
    - le corps : cou → épaule et bras → avant-bras → bracelet et poing tendu → poing au premier plan ;
    - **contrôle 4** sur les bras et les poings ;
    - le vêtement : maillot → ceinture → pantalon.
  - Ensuite :
    - repasser le trait (tête, puis corps) ;
    - les aplats (le maillot, puis la ceinture, le bracelet et la bouche) ;
    - les hachures, puis les effets en option ;
    - gommer et contrôle final.
  - **Un zoom avec une grille de 1 cm** pour chaque partie, avec les repères A à K en orange.
- **Recherches ajoutées** :
  - Le principe de segmentation (Mayer ; méta-analyse de Rey et al. 2019) : on apprend mieux avec des segments courts et cohérents, surtout pour un contenu complexe et des débutants.
  - L'ordre japonais du visage : cercle, ligne médiane, lignes guides, puis les parties (Clip Studio).
  - L'ordre des cheveux : frange, côtés, arrière, en grosses mèches qui partent du crâne (Clip Studio, Skyrye Design).
  - Le trait long qui se trace depuis le coude (Clip Studio).
- **Comment les parties ont été découpées** :
  - 16 zones polygonales tracées par une IA de vision (en session), contrôlées sur des planches de couleur, puis corrigées. Corrections faites : les mèches au-dessus du cou, la limite entre la ceinture et la jambe, le bas du pan gauche.
  - Un pixel hors zone prend la zone la plus proche.
  - Le contour d'un aplat noir va avec le vêtement auquel il appartient (le maillot, la ceinture, le bracelet ou la bouche), et il est tracé **à l'intérieur** du noir.
- **Vérifications** :
  - Les étapes réunies couvrent **100 %** de l'encre de l'original (moins le texte), sans aucun pixel ajouté.
  - Les positions écrites dans les consignes ont été mesurées sur les traits eux-mêmes (extrémités des composantes) et corrigées là où la première lecture était fausse : la bouche, le nez, la ligne du sourcil, l'ongle du pouce.
- **Ce que ça dit pour l'appli** `[hypothèse]` : le découpage par parties reste fidèle par construction (H4, H20), mais il a demandé un vrai travail d'IA : tracer les zones, vérifier, corriger. C'est ce que H18 doit prouver qu'une IA fait seule.
