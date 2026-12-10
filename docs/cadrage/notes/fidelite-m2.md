# Note — fidélité de la case entière (M4.9, porte M2)

Moteur : `main` à 7cc1fc9, copié dans `~/analyses/modele/` (M4.8). Une analyse par case, dans
`~/analyses/<case>/`, sur Opus, avec la consigne de `CONSIGNE.md`. Grille : docs/cadrage/04-grille.md.
Aucune case ni capture dans le dépôt : seulement les résultats.

Mesures, mêmes commandes sur les quatre dossiers (2026-12-10) : pixels ajoutés et points par polygone
par `~/analyses/mesures/mesurer_m49.py <dossier>` (hors dépôt ; il relève, comme le test CA-13, les
masques que dessinent les étapes au décompte final de `construire.py`, sur une copie du dossier) ;
coût par `uv run --frozen pas-a-pas-cout ~/analyses/{itachi,goku,case3,case4}` (tarifs du 2026-11-30).

| Case | Encre non dessinée | Pixels ajoutés | Points du contour | Points des parties (médiane) | Points des éléments (médiane) | Coût estimé |
|---|---|---|---|---|---|---|
| Itachi | 0 | 0 | 33 et 29 | 4 à 12 (6) | 4 à 37 (4) | 3,50 $ |
| Goku | 0 | 0 | 63 | 4 à 15 (8,5) | 6 à 20 (8,5) | 2,40 $ |
| case-3 | 0 | 0 | 27 et 17 | 4 à 12 (5) | 4 à 16 (11) | 1,73 $ |
| case-4 | 0 | 0 | 21 | 4 à 12 (5) | 4 (4) | 2,43 $ |

Médiane des coûts estimés : 2,41 $. Les quatre cases sont réussies à la grille. Mais le vérificateur ne
compte que l'encre plus sombre que 128 : sur case-3 et case-4, les traits clairs et le texte gris
disparaissent sans qu'il le voie, et la grille ne note pas les étapes des éléments (à trancher en
M4.10).

## Itachi complet — notée le 2026-12-10

Analyse : ~/analyses/itachi/ (1200 × 573 px, Itachi et Sasuke)
Vérificateur : `verifier.py` → encre non couverte 0 px ; `construire.py` → 47 écrans, couverture non
couverte = 0 ; réussi
Aucun pixel ajouté : 0 px (étapes dessinées hors encre, relevées au décompte final de `construire.py`)
Points par polygone des zones (Q8) : contour du personnage 33 et 29 ; parties 4 à 12 (18 polygones, médiane 6) ; éléments 4 à 37 (25 polygones, médiane 4)
Coût estimé (`pas-a-pas-cout`, à titre d'information) : 3,50 $
Éléments déclarés (11) : Sasuke (personnage) ; bulle « TOK » et son texte ; onomatopée « WRRBLE » ;
traits de tremblement et gouttes de sang (effets) ; pluie, nuages, tronc et branches, rochers (décor) ;
points de trame des rochers et du tronc (trame).

| Élément | Verdict | Erreur nommée (si fausse) / remarque |
|---|---|---|
| 00 Préparation | juste | Cadre 27,5 × 13,11 cm sur A4 paysage ; rapport à 0,02 % de celui de la case. |
| 01 Cadre et tiers | juste | |
| 02 Masses et axes | juste | |
| 03 Repères | juste | 14 repères. |
| 04 Contrôle c1 | juste | « F presque à l'aplomb de A » : 0,41 cm d'écart, le plus lâche des quatre. |
| 05 Tête en volume | juste | |
| 06 Corps en volume | juste | Pas d'ellipse de cage thoracique (buste sous la cape). |
| 07 Contrôle c2 | juste | Le cylindre de l'avant-bras tracé en 06 (1,8 → 2,8 cm) est plus étroit que les largeurs annoncées par c2 (2,25 → 3,44 cm, mesurées sur l'encre) ; le rapport 1,5 tient. |
| Contrôle n° 3 : le visage | juste | |
| Contrôle n° 4 : le bras et la main | juste | |
| Partie tirée 1 : Les mèches devant le visage et sous le menton | juste | Deux mèches dites « à droite » dans la consigne. |
| Partie tirée 2 : Le haut de la chevelure | juste | |
| Partie tirée 3 : La cape | juste | |

Sortie du tirage : ['Les mèches devant le visage et sous le menton', 'Le haut de la chevelure', 'La cape']
Verdict de la case à la grille : réussie, parce que le vérificateur réussit, que toutes les étapes de
construction et tous les contrôles sont justes, et que les 3 parties tirées sont justes.

Remarques de Grégory sur les éléments (la grille ne les note pas) :
- **Sasuke** : une seule étape, beaucoup trop grosse et pas assez détaillée ; un amateur ne peut pas
  ajouter Sasuke d'une traite, avec tous ses détails, à partir de cette étape.
- **Ordre des éléments** : logique, mais chaque élément est intégré trop vite, en une seule passe, ce
  qui n'est pas conforme à ce qui est fait pour Itachi. Pour les débutants et la majorité des
  utilisateurs, il est impossible de continuer le dessin après Itachi.
- **« Repasser le trait : le reste de la case » et « Les aplats : le reste de la case »** : trop
  chargées.
- **Points de trame et traits de pluie** : pas clair pour un amateur, qui ne comprend pas quoi faire
  au crayon.
- **Progression sur Itachi lui-même** : l'ordre de dessin n'est pas toujours logique. Dans les aplats,
  toute la chevelure n'est pas noircie d'un coup : un petit bout reste pour la fin. Des étapes partent
  sur une autre partie du dessin, puis reviennent finir une partie commencée avant. Il manque une
  logique de progression dans le découpage des étapes.

À trancher en M4.10 : la grille adoptée (§3) ne note que les étapes 00 à 07, les contrôles et 3 parties
du personnage principal ; elle ne dit rien des étapes des éléments, qui sont l'objet de la porte M2
(« les étapes sont justes à la grille »).

## Goku — notée le 2026-12-10

Analyse : ~/analyses/goku/ (896 × 1371 px). Écart à la ligne : la case n'a pas de bulle ; ses deux
textes (« FREEZA !!!!! », « IT'S OVER !!!!! ») flottent sans contour, et le prétraitement, qui ne
reconnaît que le texte enfermé dans une bulle, ne les relève pas.
Vérificateur : `verifier.py` → encre non couverte 0 px ; `construire.py` → 44 écrans, couverture non
couverte = 0 ; réussi
Aucun pixel ajouté : 0 px
Points par polygone des zones (Q8) : contour du personnage 63 ; parties 4 à 15 (20 polygones, médiane 8,5) ; éléments 6 à 20 (6 polygones, médiane 8,5)
Coût estimé (`pas-a-pas-cout`, à titre d'information) : 2,40 $
Éléments déclarés (6) : les deux cris (texte) ; quatre débris hachurés (décor). Aucun effet déclaré.

| Élément | Verdict | Erreur nommée (si fausse) / remarque |
|---|---|---|
| 00 Préparation | juste | Cadre 17,91 × 27,4 cm sur A4 portrait ; rapport à 0,02 % de celui de la case. |
| 01 Cadre et tiers | juste | |
| 02 Masses et axes | juste | |
| 03 Repères | juste | 13 repères. |
| 04 Contrôle c1 | juste | |
| 05 Tête en volume | juste | La ligne des yeux penche de 10°, celle du bas du nez de 2° : non parallèles. |
| 06 Corps en volume | juste | |
| 07 Contrôle c2 | juste | « Presque carrée » compare la largeur du poing (4,60 cm) à l'oblique L–M (4,64 cm) ; la boîte tracée fait 5,3 cm de haut. |
| Contrôle n° 3 : le visage | juste | |
| Contrôle n° 4 : les bras et les poings | juste | |
| Partie tirée 1 : Les mèches du front | juste | Il fait des bouts de mèches sans pousser le trait, alors qu'il pourrait continuer et raccorder les mèches, au lieu d'en faire une par-ci par-là, à moitié. |
| Partie tirée 2 : Le bas de la tenue | juste | Peut-être un peu trop conséquente. |
| Partie tirée 3 : L'oreille | juste | Le « pourquoi » dit « l'oreille va du haut de l'œil au bas du nez » : le haut de l'oreille D est 1,46 cm au-dessus de l'œil B. |

Sortie du tirage : ['Les mèches du front', 'Le bas de la tenue', "L'oreille"]
Verdict de la case à la grille : réussie, parce que le vérificateur réussit, que toutes les étapes de
construction et tous les contrôles sont justes, et que les 3 parties tirées sont justes.

Remarques de Grégory sur les éléments (la grille ne les note pas) :
- **Les deux cris** : pas facile de dessiner tout un texte d'un coup. Sur « FREEZA », des parties sont
  déjà noircies dans l'étape de croquis et le reste non, ce qui n'a pas de sens : la mise en noir
  devrait être une seule et même étape. (Hypothèse de l'agent, à vérifier : les traits épais des
  lettres sont classés en partie comme aplats, en partie comme traits, et l'étape de croquis d'un
  élément montre toute son encre depuis M4.3.)
- **Débris hachurés** : clairs.
- **« Le reste de la case »** (trait et aplats) : suivables ici (6 éléments).
- **Progression** : plus logique que sur Itachi, hormis le texte noirci en partie sans raison, la
  tendance à dessiner des choses isolées sans les relier dans une même étape (des mèches séparées), et
  le bas de la tenue, un peu massif.

## case-3 — notée le 2026-12-10

Analyse : ~/analyses/case3/ (680 × 483 px ; deux personnages, une bulle avec son texte). Écarts à la
règle de choix (04-grille.md §1) : case choisie par Grégory et prise sur le Web, ni tirée au sort ni
numérisée depuis un volume ; image basse définition, environ 31 % de pixels gris (trames lissées). Le
moteur ne compte comme encre que les pixels plus sombres que 128.
Prétraitement : la bulle touche le bord haut, son contour est ouvert et elle n'est pas reconnue (limite
notée en M4.5) ; à sa place, la tête du vieil homme est prise pour une bulle (x = 0 à 373), aucun texte
n'est relevé, et des mèches de cheveux sont prises pour des trames.
Vérificateur : `verifier.py` → encre non couverte 0 px ; `construire.py` → 38 écrans, couverture non
couverte = 0 ; réussi
Aucun pixel ajouté : 0 px
Points par polygone des zones (Q8) : contour du personnage 27 et 17 ; parties 4 à 12 (17 polygones, médiane 5) ; éléments 4 à 16 (3 polygones, médiane 11)
Coût estimé (`pas-a-pas-cout`, à titre d'information) : 1,73 $
Éléments déclarés (3) : le vieil homme (personnage) ; la bulle et son texte, placés avant l'épaule
qu'ils recouvrent.

| Élément | Verdict | Erreur nommée (si fausse) / remarque |
|---|---|---|
| 00 Préparation | juste | Cadre 25 × 17,76 cm sur A4 paysage ; rapport à 0,01 % de celui de la case. |
| 01 Cadre et tiers | juste | |
| 02 Masses et axes | juste | |
| 03 Repères | juste | 13 repères. |
| 04 Contrôle c1 | juste | Une seule des quatre mesures est chiffrée en cm. |
| 05 Tête en volume | juste | |
| 06 Corps en volume | juste | Pas d'ellipse de cage thoracique. |
| 07 Contrôle c2 | juste | Égalités de distances (compas ou report de longueur). |
| Contrôle n° 3 : le visage | juste | |
| Contrôle n° 4 : la main | juste | |
| Partie tirée 1 : Le nez | juste | Proportions justes. |
| Partie tirée 2 : L'oreille | juste | Proportions justes ; « noircis le lobe » dès le croquis. |
| Partie tirée 3 : L'épaule et le dos | juste | |

Sortie du tirage : ['Le nez', "L'oreille", "L'épaule et le dos"]
Verdict de la case à la grille : réussie, parce que le vérificateur réussit, que toutes les étapes de
construction et tous les contrôles sont justes, et que les 3 parties tirées sont justes.

Remarques de Grégory (la grille ne les note pas) :
- **Rendu d'une case claire** : fidèle dans les proportions et dans les zones plus ou moins appuyées,
  mais le modèle est très clair : la veste, qui devrait être un vrai aplat pour un débutant, sort en
  petits points successifs.
- **Le vieil homme** : une seule étape, trop grosse. Contrairement à Sasuke, qui était complet et
  détaillé, il est fait de traits inachevés et trop clairs, comme une esquisse non repassée. Les traits
  les plus clairs du modèle ont en partie disparu, ce qui laisse des blancs sur son visage là où il
  ne devrait pas y en avoir. (Note de l'agent : le vérificateur affiche 0 parce que ces traits clairs,
  au-dessus de 128, ne comptent pas comme encre ; « 100 % de l'encre » ne dit rien de l'encre que le
  seuil écarte.)
- **La bulle** : aucune indication d'aide, et son trait est trop clair : son contour n'est pas fermé.
- **Le texte** : écrit en une fois, sans aide (les lignes guides chiffrées ne suffisent pas).

## case-4 — notée le 2026-12-10

Analyse : ~/analyses/case4/ (665 × 1850 px ; un personnage de face, une arme sur l'épaule, un texte
sans bulle). Page tirée au sort dans un volume de Grégory. Écarts à la règle de choix (04-grille.md
§1) : la page porte deux cases, et Grégory a pris la seconde (celle de l'héroïne) alors que la règle
désigne la première ; photo au téléphone (vivo), pas une numérisation : papier gris (blancs vers 210),
éclairage inégal, image de biais et en partie floue. La case est coupée en haut, à droite et en bas par
le cadrage de la photo ; Grégory a choisi de la garder plutôt que de reprendre la photo. Préparation de
l'agent : photo redressée de 1,25°, recadrée sur la case, réduite à 665 × 1850 px, gris non retouchés.
Pixels plus sombres que 128 (comptés comme encre) : 38,9 % ; gris de 128 à 200 : 42,5 %.
Prétraitement : aucune bulle, masque du texte vide (le texte n'a pas de contour ; dans sa zone, 194 px
seulement sont plus sombres que 128, contre 15 015 px plus sombres que 200), 3 trames de quelques
dizaines de px, 1 189 composantes.
Vérificateur : `verifier.py` → encre non couverte 0 px (67,29 px/cm) ; `construire.py` → 39 écrans,
couverture non couverte = 0 ; réussi
Aucun pixel ajouté : 0 px
Points par polygone des zones (Q8) : contour du personnage 21 ; parties 4 à 12 (19 polygones, médiane 5) ; éléments 4 (3 polygones)
Coût estimé (`pas-a-pas-cout`, à titre d'information) : 2,43 $
Éléments déclarés (3) : le texte (texte) ; le bord gauche de la case (décor) ; les lignes de vitesse
et les éclats (effet).

| Élément | Verdict | Erreur nommée (si fausse) / remarque |
|---|---|---|
| 00 Préparation | juste | Cadre 9,88 × 27,5 cm sur A4 portrait ; rapport à 0,05 % de celui de la case. |
| 01 Cadre et tiers | juste | |
| 02 Masses et axes | juste | 4 masses ; ligne d'action du sommet des cheveux à l'entrejambe. |
| 03 Repères | juste | 14 repères ; deux (bout du manche, pointe de la griffe) sur le bord coupé de la case. |
| 04 Contrôle c1 | juste | « Le menton à mi-hauteur du cadre » : 0,19 cm d'écart, le plus lâche. |
| 05 Tête en volume | juste | |
| 06 Corps en volume | juste | Pas de cylindre de bras : bras cachés par la veste ou hors de la photo. |
| 07 Contrôle c2 | juste | Égalités de distances, à 0,05 cm près. |
| Contrôle n° 3 : le visage | juste | Égalités de distances, à 0,05 cm près. |
| Contrôle n° 4 : le corps et l'arme | juste | Égalités de distances, à 0,03 cm près. |
| Partie tirée 1 : Les bandes noires sous les yeux | juste | |
| Partie tirée 2 : La poitrine | juste | Seuls les traits les plus visibles de la poitrine sont demandés, alors que d'autres traits du modèle composent cette partie ; la courbe et les hachures n'ont aucune position. |
| Partie tirée 3 : Les joues, la mâchoire et le menton | juste | Le trait obtenu ressemble en partie aux joues, et davantage à une ombre. |

Sortie du tirage : ['Les bandes noires sous les yeux', 'La poitrine', 'Les joues, la mâchoire et le menton']
Verdict de la case à la grille : réussie, parce que le vérificateur réussit, que toutes les étapes de
construction et tous les contrôles sont justes, et que les 3 parties tirées sont justes.

Remarques de Grégory (la grille ne les note pas) :
- **Traits clairs** : comme sur case-3, les traits les plus clairs et les moins appuyés (les rayures du
  fond, certaines parties de l'héroïne) ne se voient pas à la fin.
- **Le texte** : on ne voit presque pas le texte ni la bulle du modèle. (Note de l'agent : le texte,
  gris sur la photo, est presque tout au-dessus du seuil de 128 ; le vérificateur ne le compte donc pas
  comme encre non couverte.)
- **Sur les quatre cases** : le rendu d'ensemble, et surtout les zooms, montrent des traits sur des
  formes pixelisées, pas de vrais coups de crayon.
