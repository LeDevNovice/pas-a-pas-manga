# Checkpoint R — porte M1 : recomposition dans le navigateur (appétit 2)

Préparé le 2026-12-08 par l'agent (skill close-milestone), pour relecture par Grégory.
Plage relue : `3ab525f..bc67dcd`, c'est-à-dire du plan de l'appétit 2 adopté jusqu'à la mesure sur le téléphone (13 commits).
Ligne du plan : M3.12 (`humanGate: R`). Seul Grégory la passe à `done`.

## Verdict de la porte M1 : **échouée**

| Critère (pitch-2 §3 « Les portes » ; REQ-50, REQ-52) | Mesure | Tenu ? |
|---|---|---|
| Étapes identiques au pixel près : case synthétique | 16 étapes identiques au moteur en Python (Chromium, M3.9) | oui |
| Étapes identiques au pixel près : exemple (Revoy, 2 556 × 1 786 px) | 35 étapes identiques (Chromium, M3.9) | oui |
| Étapes identiques au pixel près : Itachi (1 200 × 573 px, hors dépôt) | 38 étapes identiques sur 38 (Chromium, M3.11) | oui |
| Composition d'une case de 4 000 px en 30 s au plus sur le téléphone de référence | vivo Y33s, Chrome 158 : **211,6 s** au premier chargement, **192,6 s** et **191,6 s** aux rechargements (M3.11) | **non**, environ 6,4 fois le seuil |

L'identité au pixel tient. Le temps ne tient pas, et de loin. Même sur le poste, en Python natif, la
case synthétique prend 116 s (M3.10). Le retard ne vient donc pas surtout de Pyodide : c'est le coût du
moteur lui-même sur une case de 4 000 px. Le **repli décidé d'avance** s'applique : l'encre est livrée
par le service (pitch-2 §3, no-go 1 levé ; plan.md de la proposition 2026-12-02, §4 « Repli de M1 »).
Il ne prend effet qu'une fois adopté par Grégory (voir §6).

## 1. Ce que le jalon a livré

| Ligne | Livré | État |
|---|---|---|
| M3.1 | Micro-entreprise déclarée, Stripe ouvert en mode test | **todo** (humaine, indépendante du code) |
| M3.2 | Téléphone de référence : vivo Y33s (Helio G80, 8 Go), dans product.md et REQ-52 | done (humain) |
| M3.3 | Case de l'exemple (CC BY 4.0) et son analyse dans `tests/donnees/exemple/`, avec crédit | done (humain) |
| M3.4 | NumPy, SciPy, Pillow, OpenCV épinglés sur Pyodide 314.0.8 | done |
| M3.5 | `couches.calculer_couches(case)` en mémoire ; `Moteur` reçoit les couches | done |
| M3.6 | `composer.composer_pas_a_pas(case, analyse)`, cœur pur ; police DejaVu dans le paquet | done |
| M3.7 | `scripts/recuperer_pyodide.py` : Pyodide et ses roues contrôlés par SHA-256, roue `analyse` + `moteur` | done |
| M3.8 | CI : cache et récupération de Pyodide avant `verify.mjs --ci` | done (humain) |
| M3.9 | Page livrée `site/livree/` : compose les étapes dans le navigateur, refus affiché, aucune requête sortante | done |
| M3.10 | Case synthétique 4 000 × 1 910 px, temps « depuis l'ouverture », `scripts/servir_livree.py` | done |
| M3.11 | Itachi rejoué (38/38) ; trois mesures sur le vivo Y33s | done (humain) |
| M3.12 | Ce paquet | todo (humain, R) |

## 2. Preuves

### Portes du dépôt (2026-12-08, sur bc67dcd)

- `node scripts/harness/verify.mjs` → `✔ plan`, `✔ requirements`, `✔ guard (staged)`, `✔ project check` ;
  Ruff, mypy, pytest **188 passed** en 224,7 s (avec les 4 tests du navigateur). Il reste l'avertissement
  de dépréciation pytest sur la fixture `base_url` de la fausse porte, déjà là avant ce jalon.
- CI sur `main` avec l'étape Pyodide : run 47544405575 → success (M3.8).

### Identité au pixel (REQ-50, CA-50)

- `uv run --frozen pytest tests/navigateur` → 4 passed : synthétique (16 étapes) et exemple (35 étapes)
  identiques aux images de `composer_pas_a_pas` en Python, aucune requête sortante ; temps ; refus (M3.9).
- Itachi : `uv run --frozen pytest tests/navigateur/test_page_livree.py -k "req50 and locale" --case …
  --analyse docs/cadrage/test-aveugle-itachi/analyse.json` → 1 passed, 38 étapes, 0 pixel d'encre non
  dessiné (M3.11). La case est restée sur le poste.
- Un écart a été trouvé puis corrigé en M3.9 : le Pillow de Pyodide n'a pas raqm. `moteur.font` force la
  mise en page `BASIC`, et les empreintes de caractérisation ont été relevées à nouveau (le texte des
  images seulement).
- Versions alignées (M3.4) : NumPy 2.4.6, SciPy 1.18.0, Pillow 12.2.0, OpenCV 4.11.0.86, relues dans le
  `pyodide-lock.json` officiel de 314.0.8.

### Temps (REQ-52, CA-52)

| Où | Case | Temps |
|---|---|---|
| Poste, Python natif | exemple 2 556 × 1 786 | 43 s (M3.10) |
| Poste, Python natif | synthétique 4 000 × 1 910 | 116 s (M3.10) |
| Poste, Chromium (test REQ-52) | synthétique 4 000 × 1 910 | 112 s (M3.10) |
| vivo Y33s, Chrome 158, 1er chargement | synthétique | 211,6 s (M3.11) |
| vivo Y33s, rechargements | synthétique | 192,6 s ; 191,6 s (M3.11) |

Seuil : 30 s. Le seuil est marqué `[hypothèse : seuil]` dans le pitch. Mais même un seuil dix fois plus
large n'irait qu'à peine au-delà de la mesure du téléphone, et le moteur natif ne tient pas 30 s sur le poste.

## 3. Décisions prises pendant le jalon

Tirées de `git log 3ab525f..HEAD --grep "Decision:"`, avec les décisions humaines prises dans les notes :

- **Q5 (Grégory)** : le téléphone de référence est le vivo Y33s, plus lent que la cible « milieu de gamme
  2022-2023 », ce qui rend la porte plus sévère (M3.2).
- **Cœur du moteur** : il rend des images PIL sans perte, et le JPEG q82 reste dans l'enveloppe `construire.py` (M3.6).
- **Pyodide servi par nous, sur la même origine** (ADR-0008) plutôt que par un CDN, pour qu'aucun tiers
  ne voie l'adresse IP de l'acheteur (M3.7).
- **Mise en page `BASIC` des textes partout**, parce que le Pillow de Pyodide n'a pas raqm. La case et
  l'analyse passent par l'adresse, et les images sont en PNG (M3.9).
- **Case synthétique dessinée par un programme** (20 parties, 3 lignes de séparation) plutôt que l'exemple
  agrandi (M3.10).

## 4. Risques ouverts et suites (tirés des notes de progrès)

**Liés au repli**
- **Temps du moteur natif** : 116 s pour une case de 4 000 px sur le poste. Si le service compose l'encre,
  ce temps (multiplié par le processeur de l'instance, ADR-0010) s'ajoute à chaque livraison. La promesse
  de 24 h (REQ-105) reste loin, mais la mémoire et le temps de l'instance ne sont pas mesurés.
- **Où vivent les images d'étape** : c'est la question ouverte du plan.md, §4 point 1. Garder deux ans des
  images qui contiennent l'encre de la case contredit « la case ne reste pas sur le service »
  (technical.md §1.2).
- Le code de M3.5 à M3.10 reste utile au repli : le cœur pur `composer_pas_a_pas` est précisément ce que
  le service appellerait. Pyodide, la roue, `site/livree/` et `tests/navigateur` ne servent plus qu'à la
  page livrée composée dans le navigateur. Les retirer revient à Grégory, jamais à une suppression
  silencieuse de tests (plan.md §4 point 3).

**Petites dettes**
- `entry_points.txt` de la roue déclare encore `pas-a-pas-cout` et `pas-a-pas-stabilite`. C'est sans
  effet dans Pyodide, mais la roue serait cassée par un `pip install` (M3.7).
- `construire_roue` attend une seule roue dans `dist/`. Il faut vider `dist/` après un changement de version (M3.7).
- Monter Pyodide impose de relire son `pyodide-lock.json` et d'épingler à nouveau les quatre versions (M3.4).
- `pages.yml` publie `site/` entier, donc `site/livree/` aussi, alors qu'elle ne marche pas sans Pyodide (M3.9).
- Les clés des couches (`ink`, `aplats`, `lines`, `small`) n'ont pas encore les noms du glossaire (M3.5).
- L'avertissement pytest sur `base_url` (fausse porte) est toujours là.

## 5. Relecture au contexte neuf du jalon entier

Le relecteur `reviewer` a appliqué le skill review-change à la sortie de
`node scripts/harness/review-prompt.mjs --line M3.12 --range 3ab525f..HEAD` (214 Ko, lue par morceaux),
catégories 1 à 4 seulement. Voici son verdict, sans retouche :

> Review of checkpoint R (M3.12, range 3ab525f..HEAD, commits 717440b to bc67dcd), categories 1 to 4 only.
>
> The review prompt I worked from is /tmp/claude-1000/s/073465871053/scratchpad/review-R.txt.
>
> **Finding 1 (Correctness: a characterization reference was replaced without the review G3 requires)**
>
> - **Where:** `/home/gsaison/pas-a-pas-manga/tests/test_moteur_caracterisation.py`, the `IMAGES_ETAPES` block (about lines 294 to 313 of the reviewed diff), changed in commit 8787ffd (`feat: compose the steps of a case in the browser`, M3.9).
> - **What happened:** M3.6 pinned `IMAGES_AVANT_M3_6`, the SHA-256 of the 15 step images that `construire.py` produced before the refactor. M3.9 found that the Pillow 12.2.0 in Pyodide has no raqm. It then switched `moteur.font` to `ImageFont.Layout.BASIC` (`/home/gsaison/pas-a-pas-manga/src/pas_a_pas/moteur/moteur.py`, `def font`). That changed the text pixels of every step image, so it deleted all 15 pinned hashes and wrote in the new output of the changed code as `IMAGES_ETAPES`. All of this went into the same `feat:` commit.
> - **Concrete failing case:** at HEAD, `test_composer_images_identiques_a_construire` with the old `IMAGES_AVANT_M3_6` fails on all 15 steps. The native engine (`construire.py`) no longer produces the images it produced at the end of appetite 1. The test went green only because the expected values were re-recorded from the new code.
> - **Why it counts:** this is the case decision G3 covers. `/home/gsaison/pas-a-pas-manga/docs/plan/proposals/2026-12-02/appetit-2/plan.md`, line 89: "si un test de caractérisation change, diff d'images, revue, puis nouvelle référence dans un `refactor:` séparé". The M3.4 plan line says the same and adds "Jamais de changement de référence sans cette revue." Line 18 also says the text/FreeType risk is "mesuré par M3.9 et tranché par la porte M1". The cause here is exactly a Pyodide versus desktop difference in the text renderer.
> - **What the record shows:** the commit's `Decision:` line and `/home/gsaison/pas-a-pas-manga/docs/plan/progress/M3.9.md` record the agent's choice. There is no before/after image diff, no validation by Grégory, and no separate `refactor:` commit.
> - **What closes it:** history cannot be rewritten. Grégory needs to look at the before/after step images for the BASIC change and record his validation, or rejection, of the new reference in `docs/plan/checkpoints/R.md`. That is where G3 says this risk is decided.
>
> **Checked and found sound**
>
> - **Identity evidence for the gate:**
>   - synthetic case: 16 steps
>   - example: 35 steps
>   - Itachi: 38 identical out of 38 (`/home/gsaison/pas-a-pas-manga/docs/plan/progress/M3.11.md`)
>
>   Pixels are compared after PNG decoding, against the same engine run in Python.
> - **Time on the reference phone (vivo Y33s):** 211.6 s, 192.6 s and 191.6 s, against a limit of 30 s. The gate fails on the time criterion, so the fallback in the M3.12 line applies.
> - **Wheel content:** the wheel leaves out `cout` and `stabilite`, as ADR-0009 requires, and a test checks this.
> - **Wheel install:** it is loaded with `loadPackage` by URL, so no dependencies are resolved.
> - **Pyodide download:** the SHA-256 is checked both on download and in the cache, and the tests use no network.
> - **Local server (`/home/gsaison/pas-a-pas-manga/scripts/servir_livree.py`):** it serves `site/`, the Pyodide cache, the wheel and a temporary data folder. `translate_path` drops `..` segments, so no path traversal.
> - **Page messages:** errors are written with `textContent`.
> - **Notes and commits:** no secrets or personal data, and no Itachi image in the repository.
> - **Specs:** product.md, requirements.md (REQ-52, CA-52) and CONTEXT.md ("Couches") agree with the code. I found no layer or ADR rule broken.
>
> BLOCK

Note de l'agent : le BLOCK porte sur la revue d'images G3 qui n'a pas été faite en M3.9. Pour que
Grégory puisse trancher, l'agent a fait le diff d'images après la relecture. Il a composé les 34 images de
l'exemple deux fois avec le code de HEAD : une fois avec la mise en page `BASIC` (la référence actuelle),
une fois avec `RAQM` (celle d'avant M3.9, raqm présent sur le poste). Résultat :

- **34 étapes différentes sur 34**, et toutes les différences sont dans le texte des étiquettes :
  - 775 pixels pour les étapes à titres seuls, zone (49, 18)–(947, 33) : « Sur le modèle », « Sur ta feuille » ;
  - 4 331 à 4 407 pixels quand l'étiquette du zoom est présente, zone jusqu'à y = 810 : « Zoom · grille de 1 cm, repères en orange ».
- **Aucun trait, aplat, repère ni grille ne change.** BASIC resserre un peu le crénage : le texte est plus
  étroit de quelques pixels, et il garde la même police, la même taille et le même contenu.
- Les images (`etape-NN-basic.png`, `-raqm.png`, `-diff.png`, plus `etape-05-comparaison.png`, où l'on
  voit de haut en bas BASIC, RAQM puis le masque des différences) sont dans le scratchpad de la session :
  `/tmp/claude-1000/s/073465871053/scratchpad/g3-basic-vs-raqm/`, hors du dépôt. Le script est
  `/tmp/claude-1000/s/073465871053/scratchpad/g3.py`.

Lever ce BLOCK revient à Grégory (§6, point 2).

## 6. Ce que Grégory doit faire ou décider

1. **Relire ce paquet**, constater le verdict de la porte M1 (échouée sur le temps), puis passer M3.12 à
   `done` (lui seul).
2. **Lever le BLOCK du relecteur (§5) : valider, ou refuser, la référence de caractérisation `BASIC`**
   (G3), d'après le diff d'images de la note de l'agent. Il faut écrire la décision ici. Recommandation de
   l'agent : la valider, car seul le crénage du texte des étiquettes change. Avec le repli, l'identité
   navigateur–poste ne compte plus pour la livraison, mais garder `BASIC` ne coûte rien et laisse les tests
   du navigateur verts.
3. **Écrire ADR-0014**, qui remplace ADR-0009 : le service compose les images d'étape avec le moteur natif.
   Il faut y trancher **où vivent ces images** : (a) les produire à la livraison et les garder avec
   l'analyse, en le disant dans la politique de confidentialité ; ou (b) les envoyer une seule fois en PDF
   par e-mail, puis les supprimer. Passer ADR-0009 à « Superseded ».
4. **Réécrire les exigences [recomposition]** (REQ-50, REQ-51, REQ-52, REQ-55 à REQ-58) sous de nouveaux
   identifiants. Il faut aussi revoir REQ-59 et REQ-82 (l'empreinte et la case gardée sur l'appareil n'ont
   plus de raison d'être), et ajuster technical.md §1.2 (« le service ne livre jamais l'encre… tant que M1
   tient »).
5. **Adopter les lignes de remplacement avant M6** (plan.md §4 point 3) :
   - M6.10 (empreinte) et M7.7 (seuil) sont retirées si REQ-59 tombe ;
   - M7.6 devient `feat: render the steps on the service and deliver them` ;
   - M7.8 (case redonnée) est retirée ;
   - M3.8 et `tests/navigateur` : à garder ou à retirer, au choix de Grégory et explicitement.
6. **M3.1** (micro-entreprise, Stripe en test) est toujours `todo`. C'est indépendant de cette porte, mais
   le SIRET débloque M6.16.
7. Si possible, **mesurer le temps et la mémoire du moteur natif sur l'instance du service** (ADR-0010)
   avant M7.6, pour une case de 4 000 px.

## 7. Décisions de Grégory (2026-12-08)

Grégory a donné son accord, en conversation, aux recommandations de l'agent sur chaque point du §6 :

1. **Référence de caractérisation `BASIC` validée** (G3), après revue du diff d'images de la note du §5 :
   seul le crénage du texte des étiquettes change, aucun trait, aplat, repère ni grille. **Le BLOCK du
   relecteur est levé.**
2. **Porte M1 échouée, repli adopté** : le service compose les images d'étape avec le moteur natif (option
   A). Le risque juridique, jugé élevé par la recherche (Wizzgo, VCAST), est accepté en connaissance de
   cause (technical.md §1.1, rang 4 : « préférée, pas une condition »). Ont été écartées : l'optimisation du
   moteur (une tentative sans gain, la suivante serait une refonte), l'assouplissement du seuil (arrêt d'un
   onglet en arrière-plan sur Android, mémoire), le mode mixte (deux chemins de livraison).
3. **ADR-0014, images d'étape** : composées à la livraison, servies à la seule page livrée de la commande,
   **supprimées 30 jours après la livraison**, hors sauvegardes, ce que dit la politique de
   confidentialité. Écartées : garde de deux ans (stock de reproductions), PDF unique par e-mail (contraire à
   la page web, copie chez le prestataire d'e-mail, nouvelle dépendance).
4. **Exigences** : REQ-50 à REQ-52, REQ-55 à REQ-59 et REQ-82 sont retirées. Leurs identifiants restent
   définis, avec la mention « retirée », pour la trace des lignes faites. De nouvelles règles sont ajoutées à
   partir de REQ-137.
5. **Chaîne Pyodide gardée** : `site/livree/`, `tests/navigateur`, l'étape Pyodide de la CI et
   l'alignement des versions restent en place, comme trace des lignes M3.9 et M3.10. Les retirer
   ferait échouer `requirements-check` (REQ-50 et REQ-52, citées par des lignes faites, doivent rester
   nommées par un test).

La proposition qui met ces décisions en œuvre (ADR, exigences, specs, plan) est dans
`docs/plan/proposals/2026-12-08/repli-m1/`. Grégory l'adopte dans son terminal.

**Point ouvert, contrainte dure** : 1,4 Go de mémoire au maximum pour composer une case de 4 000 px
(mesure de l'agent, 2026-12-08). Il faut donc une DEV1-S (2 Go), à environ 6,55 €/mois selon la page de
tarifs de Scaleway (à revérifier), au-dessus du poste « hébergement 0 à 5 € » de technical.md §1.2. C'est
à Grégory de trancher (voir plan.md de la proposition, §5).
