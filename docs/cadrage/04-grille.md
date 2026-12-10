# A1 — Règle de choix des cases, grille de notation, seuils des portails

- **Statut** : Adoptée par Grégory (proposition de l'agent acceptée sans modification).
- **Date d'adoption** : 2026-12-02, avant toute notation et avant B2.
- **Sources** : `docs/cadrage/03-pitch.md` §2 (A1, A3, B2'), §3 (« La règle de choix des cases »,
  « L'exemple public », « Les cinq portails ») ; `docs/cadrage/test-aveugle-itachi/PRINCIPES.md` ;
  `docs/cadrage/test-aveugle-itachi/SCHEMA.md` (ordre des étapes produites).
- Ce qui n'a pas de source est marqué *(proposition)* : proposition de l'agent, adoptée par Grégory.

## 1. Règle de choix des cases

Reprise telle quelle du pitch §3 :

- 5 volumes de 5 séries différentes, parmi ceux que Grégory possède.
- Pour chacun, une page tirée au sort.
- On prend la première case où un seul personnage occupe au moins un tiers de la case, avec le visage
  visible. S'il n'y en a pas, on passe à la page suivante.
- Les cases sont en noir et blanc, numérisées proprement.

Précisions *(proposition)*, pour que la règle s'applique sans jugement au moment du choix :

- **Volumes retenus** : `[À TRANCHER : les 5 volumes, avec leur nombre de pages]`. Le dépôt est public :
  vous pouvez les nommer ici ou les garder dans un fichier hors du dépôt (`~/analyses/volumes.md`) et
  écrire ici seulement la date à laquelle la liste a été figée. La liste des séries sert aussi au test
  de CA-33 (QP7).
- **Tirage de la page**, une fois par volume, en notant la sortie :
  `python3 -c "import random; print(random.SystemRandom().randint(<première page>, <dernière page>))"`
- **« Un tiers de la case »** : la boîte qui englobe le personnage couvre au moins 1/3 de la surface de
  la case, mesurée sur la numérisation.
- **« Visage visible »** : au moins un œil, le nez ou la bouche se voient.
- **Noms dans le dépôt** : les cases s'appellent `case-1` à `case-5` ; aucun nom de série dans les
  fiches de notation (pitch §3 : aucun nom de série publié).

Exemple public (pitch §3) : une case de Pepper&Carrot sous CC BY 4.0, de préférence le calque de traits
des sources. Elle suit la même règle de cadrage (un personnage, au moins un tiers de la case, visage
visible) *(proposition)*.

## 2. Seuils des portails

Les seuils des cinq portails sont **ceux du pitch §3, « Les cinq portails », adoptés sans changement**
(P1 qualité, P2 coût ≤ 4,5 $ / 4,5 à 6,7 $ / au-dessus, P3 refus, P4 demande, P5 dessin).
Confirmé par Grégory le 2026-12-02.

Rappel de la règle de P1 utilisée par la grille (pitch §3, P1) : une case **échoue** si (a) le
vérificateur automatique échoue, si une étape de construction est fausse, ou si plus d'1 partie sur 3
est fausse.

## 3. Grille de notation (par case)

On note : les étapes 00 à 07, les contrôles, et 3 parties tirées au sort (pitch §3, P1 b). Pour une
analyse avec `elements` (appétit 2), on note aussi les éléments et le rendu final (§3.5).

### 3.1 Deux verdicts seulement *(proposition)*

- **Juste** : un amateur qui suit l'étape telle qu'elle est écrite et montrée obtient un dessin juste
  à cette étape.
- **Fausse** : en la suivant, il obtient une erreur visible, ou il ne peut pas la suivre. **Une étape
  fausse nomme l'erreur** (pitch §3, P1 b) : quoi, où, et la cause (repère mal placé, mesure annoncée
  fausse, ordre impossible…).

Une réserve qui ne rend pas l'étape fausse s'écrit en remarque, sans changer le verdict.

### 3.2 Étapes de construction 00 à 07

Ordre des étapes : SCHEMA.md. Ce qui rend une étape **fausse** vient de PRINCIPES.md, sauf mention.

| Étape | Elle est fausse si… |
|---|---|
| 00 Préparation | le format de la feuille ou le cadre ne permettent pas de reproduire la case (cadre qui ne tient pas sur un A4 avec marges, rapport largeur/hauteur faux de plus de 1 %, SCHEMA.md). |
| 01 Cadre et tiers | le cadre ou les tiers tracés ne correspondent pas à ceux de la case (principe 1). |
| 02 Masses et axes | les masses ne couvrent pas les grandes formes du personnage, ou la ligne d'action ne suit pas sa pose (principe 1). |
| 03 Repères | un repère ne porte pas la pose ou est mal nommé, ou il y a moins de 8 ou plus de 14 repères (principe 6). La position à 0,5 cm près est jugée par le vérificateur (P1 a), pas ici. |
| 04 Contrôle c1 | une mesure annoncée est fausse sur la case, ou le contrôle ne compare rien de mesurable à la règle (principe 5). Vérifier chaque mesure avec `python3 outils/mesurer.py point …`. |
| 05 Tête en volume | le cercle du crâne ou la croix d'orientation ne suivent pas l'orientation de la tête de la case (principe 7). |
| 06 Corps en volume | un volume contredit la pose, ou un volume manque là où la forme en a besoin (cou, cage thoracique, bras, mains en raccourci) (principe 7). |
| 07 Contrôle c2 | mêmes critères que c1, après les volumes (principe 5). |

**Étapes de construction** au sens de P1 : les étapes 00 à 07 *(proposition : le pitch ne les liste
pas ; ce sont les étapes posées avant tout trait du dessin, principe 2)*.

### 3.3 Les autres contrôles

Tous les contrôles de l'analyse au-delà de c1 et c2 (visage, bras et mains…), avec les critères de c1.
Un contrôle faux hors de c1 et c2 compte comme une étape de construction fausse : la case échoue, car
l'élève corrige son dessin d'après lui (adopté le 2026-12-02).

### 3.4 Trois parties tirées au sort

Tirage, à faire **après** la notation des étapes 00 à 07, en notant la sortie dans la fiche :

```
python3 -c "import json,random; p=json.load(open('analyse.json'))['parties']; print([x['titre'] for x in random.SystemRandom().sample(p,3)])"
```

Une partie est **fausse** si :

- elle est trop grosse pour un geste de quelques minutes (« tout le visage », « tout le corps ») (principe 11) ;
- elle ne s'appuie sur aucun repère ou trait déjà posé (principe 3) ;
- elle arrive dans un ordre impossible : détail avant le contour, vêtement avant le corps qu'il couvre,
  partie du visage hors de l'ordre du principe 8 (principes 8 à 10) ;
- une position en cm de la consigne est fausse sur la case, ou la consigne ne dit pas dans quel ordre
  tracer (principe 12).

Plus d'1 partie fausse sur 3 : la case échoue (pitch §3, P1).

### 3.5 Les éléments et le rendu final (appétit 2, porte M2)

*(Proposé le 2026-12-10 après l'échec de la porte M2 (`docs/plan/checkpoints/V.md`), adopté avec la
proposition `docs/plan/proposals/2026-12-10/correction-m2/`. Fixé avant la nouvelle mesure : il ne
change plus après la première note.)*

**Trois étapes de croquis d'éléments tirées au sort**, après la notation des §3.2 à 3.4, parmi les étapes
de croquis des éléments (une par partie d'élément, ou une par élément sans parties) :

```
python3 -c "import json,random; A=json.load(open('analyse.json')); s=[p['titre'] for e in A.get('elements',[]) for p in (e.get('parties') or [e])]; print(random.SystemRandom().sample(s,min(3,len(s))))"
```

Une étape de croquis d'élément est **fausse** si :

- elle est trop grosse pour un geste de quelques minutes : un personnage entier, tout un texte de
  plusieurs lignes (principe 11) ;
- elle ne s'appuie sur rien de déjà posé (cadre, repère, personnage, autre élément), ou ne donne aucune
  position (principe 3) ;
- elle arrive dans un ordre impossible : un élément caché avant celui qui le recouvre, une bulle après
  le texte qu'elle entoure s'il faut d'abord sa place (principes 8 à 10) ;
- elle ne dit pas comment faire au crayon ce qu'elle montre (une trame, des lignes de vitesse, des
  lettres) ;
- elle noircit une partie d'un même objet et laisse le reste sans raison écrite.

**Toutes les finitions** (« Repasser et noircir : … ») : une finition est **fausse** si un amateur ne peut
pas la faire d'une traite (trop d'objets à la fois), ou si elle repasse un élément que le croquis n'a pas
montré.

**Le rendu final** (étape « Gommer et contrôle final ») : **faux** si un trait, une lettre ou une bulle
visibles sur le modèle manquent sur la feuille, ou si une zone grise du modèle (trame) y sort en points
épars sans consigne pour l'ombrer.

La case **échoue** aussi si plus d'1 étape de croquis d'élément sur 3 est fausse, si une finition est
fausse, ou si le rendu final est faux.

## 4. Fiche de notation

Une fiche par case : `docs/cadrage/notes/<case>.md` (`exemple`, `case-1` … `case-5`) *(proposition)*.

```
# Note — <case> — <date de notation>

Analyse : ~/analyses/<case>/ ; moteur : moteur-fige-1
Vérificateur (P1 a) : <couverture non couverte = …> ; <réussi | échoué>

| Élément | Verdict | Erreur nommée (si fausse) / remarque |
|---|---|---|
| 00 Préparation | | |
| 01 Cadre et tiers | | |
| 02 Masses et axes | | |
| 03 Repères | | |
| 04 Contrôle c1 | | |
| 05 Tête en volume | | |
| 06 Corps en volume | | |
| 07 Contrôle c2 | | |
| Contrôle <nom> | | |
| Partie tirée 1 : <titre> | | |
| Partie tirée 2 : <titre> | | |
| Partie tirée 3 : <titre> | | |
| Élément tiré 1 : <titre> | | |
| Élément tiré 2 : <titre> | | |
| Élément tiré 3 : <titre> | | |
| Finition : <titre> (une ligne par élément) | | |
| Rendu final | | |

Sortie du tirage : <…>
Verdict de la case : <réussie | échouée>, parce que <…>
```

## 5. Note affichée sur la fausse porte (pour D4 de design.md)

*(proposition, à reporter dans design.md si vous la retenez)* : « Note : réussie — étapes de
construction justes : 8 sur 8 ; contrôles justes : N sur N ; parties tirées au sort justes : 3 sur 3. »

## 6. Étalonnage (A3)

Avant B2, noter avec cette grille les étapes de construction de Goku v2 et d'Itachi (pitch §2, A3).
Si un critère ne permet pas de trancher sur ces deux cas, corriger la grille **avant** B2 et changer
sa date d'adoption : après la première note de B2', elle ne change plus.
