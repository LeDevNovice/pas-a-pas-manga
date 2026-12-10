# Checkpoint V — porte M2 : toute la case est dessinée (appétit 2)

Préparé le 2026-12-10 par l'agent (skill close-milestone), pour relecture par Grégory.
Plage relue : `f46939a..da5cbd8`, c'est-à-dire de la fermeture de la porte M1 jusqu'à la notation des
quatre cases (15 commits).
Ligne du plan : M4.10 (`humanGate: V`). Seul Grégory la passe à `done` et tranche le verdict.

## Verdict de la porte M2 : **à trancher par Grégory**. Les critères écrits sont tenus, mais l'agent recommande « échouée »

| Critère (pitch-2 §3 « Les portes » ; REQ-60 à REQ-62) | Mesure (M4.9) | Tenu ? |
|---|---|---|
| 100 % de l'encre dessinée, sur les quatre cases | `verifier.py` et `construire.py` → 0 px non dessiné : Itachi 47 écrans, Goku 44, case-3 38, case-4 39 | oui, **au seuil de 128** |
| 0 pixel ajouté | `mesurer_m49.py` (méthode du test CA-13) → 0 px sur les quatre | oui |
| Étapes justes à la grille | les quatre cases sont réussies à la grille (`04-grille.md` §3) | oui, **sur ce que la grille note** |

Pris à la lettre, les trois critères sont tenus. Mais trois réserves touchent à l'objet même de la porte,
« toute la case est dessinée » pour un amateur :

1. **« 100 % de l'encre » ne compte que les pixels plus sombres que 128** (`couches.py`, glossaire
   « Encre »). Sur case-3 et case-4, les traits clairs, le texte gris et une partie de la bulle
   disparaissent du rendu, et pourtant le vérificateur affiche 0. Sur case-4, 38,9 % des pixels sont
   comptés comme encre, et 42,5 % sont des gris de 128 à 200 qui ne comptent pas. Dans la zone du texte,
   194 px sont sous 128, contre 15 015 px sous 200.
2. **La grille ne note pas les étapes des éléments.** Elle note les étapes 00 à 07, les contrôles et
   3 parties du personnage principal (`04-grille.md` §3), c'est-à-dire ce qui existait à l'appétit 1.
   La porte M2 porte justement sur les éléments. Les remarques de Grégory sur ces étapes, que la grille
   ne note pas, décrivent des étapes impossibles à suivre :
   - Sasuke et le vieil homme sont dessinés en une seule étape, trop grosse ;
   - « Pour les débutants […], il est impossible de continuer le dessin après Itachi » ;
   - « Le reste de la case » (trait et aplats) est trop chargé quand les éléments sont nombreux ;
   - on ne comprend pas quoi faire au crayon pour la trame et la pluie ;
   - le texte est écrit d'une traite et sans aide, à moitié noirci dès le croquis sur « FREEZA » ;
   - un aplat de veste sort en petits points.
3. **Le jeu de cases s'écarte de la règle de choix** (`04-grille.md` §1 ; pitch-2 §3 calendrier,
   « Goku avec bulles et 2 cases nouvelles de ses volumes ») :
   - Goku n'a pas de bulle ;
   - case-3 vient du Web, en basse définition ;
   - case-4 est la seconde case de la page tirée, au lieu de la première, et c'est une photo au téléphone,
     coupée sur trois bords.

   Les bulles fermées ne sont donc éprouvées que sur Itachi.

**Recommandation de l'agent : déclarer la porte M2 échouée.** Le pitch interdit d'ouvrir sans la fidélité
entière (pitch-2 §2 « Exception », no-go 2) et prévoit qu'on corrige d'abord le moteur, l'ouverture
reculant. Si les éléments ne peuvent pas être suivis, la case entière n'est pas dessinée par l'acheteur,
même si l'encre est couverte au pixel. Déclarer la porte réussie reviendrait à valider un seuil
(le 128) et une grille que les cases elles-mêmes ont mis en défaut. Les lignes de correction possibles
sont au §6.

## 1. Ce que le jalon a livré

| Ligne | Livré | État |
|---|---|---|
| M4.1 | Q7 et Q8 tranchées : ordre des éléments déclaré par `sequence_croquis`, phases communes, zones sans limite de points | done (humain, S) |
| M4.2 | `lire_analyse` lit `elements` ; refuse un champ hors du format, à toute profondeur, et une chaîne `data:` (REQ-64) | done |
| M4.11 | Refus d'une balise HTML hors de `p`, `ul`, `li` et `b`, ou d'un attribut, dans tout texte d'analyse (REQ-144) | done |
| M4.3 | Le moteur dessine chaque élément dans son étape de croquis, puis dans « le reste de la case » (REQ-60, REQ-62) | done |
| M4.4 | Refus d'un élément absent de la séquence (REQ-63) ; décompte de l'encre non dessinée sur tout le cadre (REQ-61) | done |
| M4.5 | `pas_a_pas.pretraitement` et `outils/pretraiter.py` : bulles, masque du texte, trames, composantes (REQ-65) | done |
| M4.7 | `SCHEMA.md` décrit les éléments ; `moteur/CONSIGNE.md` donne la consigne d'analyse | done |
| M4.8 | Modèle du dossier d'analyse mis à jour depuis `main` (7cc1fc9) | done (humain, T) |
| M4.9 | Quatre cases analysées et notées : `docs/cadrage/notes/fidelite-m2.md` | done (humain, U) |
| M4.10 | Ce paquet | todo (humain, V) |

## 2. Preuves

### Portes du dépôt (2026-12-10, sur da5cbd8)

- `node scripts/harness/verify.mjs` → `✔ plan`, `✔ requirements`, `✔ guard (staged)`, `✔ project check` ;
  pytest **257 passed**, 1 avertissement, en 256,6 s. C'est l'avertissement de dépréciation pytest sur une
  fixture de classe écrite comme méthode d'instance, déjà présent en R.
- Pas de suite plus lente à part. Les tests du navigateur sont dans pytest, et les mutations ont été
  faites ligne par ligne :
  - M4.3 : 4 mutations, de 1 à 3 échecs chacune ;
  - M4.4 : 2 mutations ;
  - M4.5 : chaque seuil neutralisé fait échouer de 1 à 3 tests ;
  - M4.7 : 8 mutations ;
  - M4.11 : 2 mutations.

### Fidélité sur les quatre cases (M4.9, hors dépôt : `~/analyses/<case>/`)

| Case | Écrans | Encre non dessinée | Pixels ajoutés | Points du contour | Parties (médiane) | Éléments (médiane) | Coût estimé |
|---|---|---|---|---|---|---|---|
| Itachi (1200 × 573) | 47 | 0 | 0 | 33 et 29 | 4 à 12 (6) | 4 à 37 (4) | 3,50 $ |
| Goku (896 × 1371) | 44 | 0 | 0 | 63 | 4 à 15 (8,5) | 6 à 20 (8,5) | 2,40 $ |
| case-3 (680 × 483) | 38 | 0 | 0 | 27 et 17 | 4 à 12 (5) | 4 à 16 (11) | 1,73 $ |
| case-4 (665 × 1850) | 39 | 0 | 0 | 21 | 4 à 12 (5) | 4 (4) | 2,43 $ |

- La médiane des coûts estimés est de 2,41 $, pour un seuil M3 de 4,5 $. Ce n'est qu'une indication :
  la porte M3 se mesure sur l'API.
- Grille : 13 verdicts « juste » sur 13 pour chaque case (étapes 00 à 07, contrôles, 3 parties tirées).
- Le prétraitement (REQ-65) a trouvé la bulle d'Itachi. Ses limites, vues sur les cases réelles :
  - texte sans bulle non relevé (Goku, case-4) ;
  - bulle ouverte sur le bord non reconnue, et tête prise pour une bulle (case-3) ;
  - mèches prises pour des trames (case-3).
- Q8 : aucune zone n'approche d'un masque au pixel. Le plus grand polygone a 63 points (un contour de
  personnage). Aucune limite chiffrée ne paraît nécessaire.

## 3. Décisions prises pendant le jalon

Tirées de `git log f46939a..HEAD --grep "Decision:"` et des notes de progrès :

- **Q7 et Q8 (Grégory, M4.1)** :
  - l'ordre des éléments est déclaré par l'analyse ;
  - un élément absent de l'ordre fait refuser l'analyse ;
  - les phases sont communes (« le reste de la case ») ;
  - aucune limite de points par polygone.
- **Refus d'un champ inconnu à toute profondeur** (M4.2), plutôt qu'à la racine seule : sinon un masque
  imbriqué passerait.
- **HTML autorisé dans un texte : `p`, `ul`, `li` et `b` sans attribut** (M4.11, décision déléguée par
  Grégory). Une balise inachevée est refusée.
- **Le croquis d'un élément montre aussi ses petits traits** (Grégory, M4.3) : sinon une trame aurait une
  étape vide (REQ-62).
- **Bulles par remplissage des trous** (scipy.ndimage) plutôt que par la hiérarchie des contours
  d'OpenCV (M4.5). Les seuils sont à recaler sur les cases réelles, ce que M4.9 montre nécessaire.
- **Consigne livrée à part** dans `moteur/CONSIGNE.md` (M4.7).
- **Une note de fidélité par case, réunies dans un seul fichier** (M4.9).

## 4. Risques ouverts et suites (tirés des notes de progrès)

**Touchant la porte**
- Le seuil d'encre à 128 fixe ce que « toute la case » veut dire (voir les réserves 1 et 2 du verdict).
- Le rendu des zooms montre « des traits sur des formes pixelisées, pas de vrais coups de crayon »
  (Grégory, M4.9, sur les quatre cases).
- La progression manque de logique sur Itachi : une chevelure noircie en deux fois, des allers-retours
  entre parties.
- La grille (`04-grille.md`) n'a pas de section sur les éléments.

**Écarts de spécification à aligner**
- technical.md §4.7 « Phases » ne dit pas que le croquis d'un élément montre ses petits traits (M4.3).
- `verifier.py` affiche encore « encre du personnage non couverte », alors qu'avec `elements` ce nombre
  porte sur tout le cadre (M4.4).
- `CONTEXT.md`, « Zone à omettre » : il porte encore « (appétit 2, proposé) », alors que REQ-61 est
  désormais codée (relecteur, §5).
- Un élément peut reprendre l'id d'une partie ou une clé interne (`_hachures`) et écraser ce masque dans
  `Moteur.M`. Le décompte non nul de `verifier.py` le montrerait (relecteur, §5).

**Petites dettes**
- `couches.py` exclut la première petite composante au lieu du fond (`[1:]`). C'est un défaut ancien, et
  le corriger change les images épinglées (M4.3).
- `grille.py` lit la police système `/usr/share/fonts/truetype/dejavu/` (M4.8).
- Les outils affichent une erreur Python brute si `case.jpg` manque (M4.5).
- `pretraiter.py` entre dans la roue Pyodide sans effet (M4.5).
- `review-prompt.mjs` ne recopie que la première ligne d'une exigence sur plusieurs lignes (M4.11).
  `scripts/harness/` appartient à Grégory.
- L'avertissement de dépréciation pytest est toujours là.
- M3.1 (micro-entreprise, Stripe en test) est toujours `todo`.

## 5. Relecture au contexte neuf du jalon entier

Le relecteur `reviewer` a appliqué le skill review-change à la sortie de
`node scripts/harness/review-prompt.mjs --line M4.10 --range f46939a..HEAD` (575 Ko, lue par morceaux),
catégories 1 à 4 seulement. Voici son verdict, sans retouche :

> I found no blocking finding in categories 1 to 4 across M4 (f46939a..da5cbd8, 15 commits: M4.1, M4.2, M4.11, M4.3, M4.4, M4.5, M4.7, M4.8, M4.9).
>
> **What I checked**
> - **Tests:** `uv run --frozen pytest` gives 257 passed, 1 warning. I ran pytest only, not `verify.mjs`, Ruff or mypy.
> - **REQ-60, 61, 62 and 63 (CA-60 to CA-63)** in `src/pas_a_pas/moteur/moteur.py` (`_elements`, `encre_non_dessinee`) and `src/pas_a_pas/moteur/composer.py`:
>   - Ink is assigned to the main character first, then to the first element whose zone contains it.
>   - With `elements`, the count covers the whole frame, `a_omettre` included; without it, the count is unchanged.
>   - The "reste de la case" steps for line work and solid areas come in the order the specs give.
>   - `tests/test_elements.py` checks exact pixel sets against masks built independently of the code (the 9,736 px, b1's 196 px, t1's 40 px, 300 and 6,000 for CA-61). No assertion copies a value from the code. The forward order, the reverse order and the refusal that names `tr1` are all tested.
> - **REQ-64 and REQ-144** in `src/pas_a_pas/analyse.py`. Changing CA-64 from "contient" to "commence par" was decided and recorded in commit 85aaafb (Grégory, with the options set aside in `docs/plan/proposals/2026-12-10/textes-html/plan.md`). I fed `_refuser_balises` about 35 bypass attempts on Python 3.14.10:
>   - **Refused:** `<img/src=x>`, `<!--><img src=x onerror=1>`, `<!---><img …>`, `<!-- --!><img …>`, `<b\x0conclick=1>`, `<svg>`, `<math><mi xlink:href=x>`, `<noscript><p title="</noscript><img …>">`, unfinished `<img src="x`, `</img>`.
>   - **Accepted:** `< img src=x>`, `</ img src=x onerror=1>`, `<![CDATA[<img …>]]>`, `<?php <img src=x> ?>`, `<!-- -- ><img …>`, unclosed `<!--<img src=x>`. In each of these, an HTML5 parser treats the img as text or a comment, so no tag gets in. An unclosed `<!--` can hide later page content but cannot add a tag; the display-side defence is planned for M7.6.
> - **REQ-65** in `src/pas_a_pas/pretraitement.py`: thresholds are named and documented. Leaving `pretraitement.py` out of the wheel matches ADR-0009, as noted in `pyproject.toml`.
> - **Spec drift:** `technical.md` §4.7, `SCHEMA.md` and `CONSIGNE.md` all agree on order, steps, overlap, coarse zones and the count. The new `Boite` entry in `CONTEXT.md` matches the code.
>
> **Not findings (no failing case), for whoever closes gate V**
> 1. The gate test "100 % de l'encre est dessinée" uses ink defined as grey below 128 (`CONTEXT.md`, "Encre"). The four cases show 0 px not drawn, but light strokes and grey text on case-3 and case-4 are left out by that threshold (`docs/cadrage/notes/fidelite-m2.md`). The measurement follows the definition, so whether it counts as "100 %" is Grégory's call in V.md.
> 2. The scoring grid has no rows for the element steps that the M2 gate is about, and Grégory judges those steps too big (same note). The gate verdict should settle this.
> 3. The `CONTEXT.md` "Zone à omettre" entry (line 17) still reads "(appétit 2, proposé)", but REQ-61 is now implemented.
> 4. Nothing stops an element from reusing the id of a part or an internal key such as `_hachures`. It overwrites that mask in `Moteur.M`. The non-zero count from `verifier.py` shows it, so it is not silent.
> 5. `docs/plan/checkpoints/V.md` does not exist yet. M4.10's own check (V.md exists with the gate verdict) is still to be done.
>
> PASS

Note de l'agent : le point 5 visait l'état d'avant ce paquet. Les points 1 et 2 rejoignent les réserves 1 et 2
du verdict, et les points 3 et 4 sont repris au §4.

## 6. Ce que Grégory doit faire ou décider

1. **Trancher le verdict de la porte M2** (réussie ou échouée), l'écrire ici, puis passer M4.10 à `done`.
2. **Si la porte est échouée** (recommandation de l'agent), ajouter les lignes de correction avant M5.
   L'ouverture recule. Pistes, à trancher une à une :
   - a. **Ce qui compte comme encre** : un seuil plus clair (vers 200), ou un seuil propre à la case
     (Otsu, fond estimé), pour que les traits clairs et le texte gris soient dessinés et comptés. Cela
     touche REQ-60, REQ-61, le glossaire et peut-être les images épinglées.
   - b. **Découper un élément en plusieurs étapes** : un personnage secondaire en parties, comme le
     personnage principal ; un texte en lignes ou en mots, avec la mise en noir dans une seule étape. Le
     format d'analyse et REQ-62 et REQ-63 sont touchés.
   - c. **« Le reste de la case » par élément ou par groupe**, plutôt qu'en une seule étape.
   - d. **Une aide au crayon pour la trame et les effets** (quoi faire, avec quel outil), dans la
     consigne ou dans le moteur.
   - e. **Une section « éléments » dans la grille**, adoptée avant la nouvelle mesure, et une nouvelle
     mesure sur quatre cases conformes à la règle de choix, dont au moins deux avec des bulles fermées.
   - f. **Le prétraitement recalé** : texte sans bulle, bulle ouverte sur le bord.
3. **Si la porte est réussie** : écrire pourquoi les réserves 1 à 3 ne l'empêchent pas, et mettre les
   pistes a à f au plan d'un appétit suivant.
4. **Préciser technical.md §4.7** (les petits traits du croquis d'un élément) et retirer « proposé » de
   l'entrée « Zone à omettre » de `CONTEXT.md`.
5. **M3.1** reste à faire, indépendamment de cette porte.

## 7. Décisions de Grégory (2026-12-10)

1. **Porte M2 échouée**, pour les réserves 1 à 3 du verdict : Grégory suit la recommandation de l'agent.
   On corrige le moteur avant M5, et l'ouverture recule (pitch-2 §2 « Exception »).
2. **Les choix de correction sont délégués à l'agent** : ce qui compte comme encre, le découpage des gros
   éléments, « le reste de la case » et ce qui entre dans la correction (« choisis le meilleur choix après
   des recherches complètes et des réflexions approfondies »). L'agent a mesuré les quatre cases et
   l'exemple, puis a tranché :
   - encre = gris < 128, ou plus sombre de 40 niveaux que le fond local (REQ-145) ;
   - rendu avec la noirceur du modèle (REQ-146) ;
   - parties d'élément déclarées par l'analyse (REQ-147) ;
   - une finition par élément (REQ-148) ;
   - une consigne au crayon par défaut pour chaque type (REQ-149) ;
   - la grille §3.5, qui note les éléments et le rendu final ;
   - une nouvelle mesure sur quatre cases conformes (M4.19), puis la porte V2 (M4.20) ;
   - le recalage du prétraitement, reporté à M5.

La proposition, avec ses mesures et les options écartées, est dans
`docs/plan/proposals/2026-12-10/correction-m2/`. Grégory l'adopte dans son terminal (son plan.md, §7).
