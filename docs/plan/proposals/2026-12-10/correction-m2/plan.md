# Proposition du 2026-12-10 : corriger le moteur après l'échec de la porte M2 (porte V)

Rédigée par l'agent. Grégory a déclaré la porte M2 échouée le 2026-12-10 (`docs/plan/checkpoints/V.md`
§7) et a délégué les quatre choix de correction (« choisis le meilleur choix après des recherches complètes
et des réflexions approfondies »). Les fichiers touchés sont à Grégory, sauf `plan.json` et `CONTEXT.md` : il
relit, puis adopte dans son terminal (§7). Rien n'est en vigueur avant l'adoption.

## 1. Ce qui change, en une phrase

Le moteur compte comme encre les traits clairs et le texte gris, peint chaque trait avec la noirceur du
modèle, découpe un gros élément en parties et finit chaque élément dans sa propre étape, avec une consigne au
crayon par défaut. La grille note enfin les éléments, puis on refait la mesure sur quatre cases conformes.

## 2. Ce que montrent les mesures (2026-12-10, sur les cases de `~/analyses/`, hors dépôt)

Scripts : `/tmp/claude-1000/s/183483388229/scratchpad/m2/` (`seuils.py`, `gris.py`, `rendu.py`,
`couverture.py`, `tailles.py`), hors du dépôt. Les images de contrôle y sont aussi, et ne sortent pas du poste.

**Part de la case comptée comme encre, selon la règle :**

| Case | Papier | < 128 | < Otsu | < 180 | < 200 | < 128 ou fond − 40 |
|---|---|---|---|---|---|---|
| Itachi | 230 | 33,0 % | 31,7 % (112) | 41,2 % | 50,8 % | +30,8 % d'encre |
| Goku | 255 | 28,9 % | 29,0 % (130) | 30,7 % | 31,5 % | +10,0 % |
| case-3 | 253 | 18,0 % | 23,0 % (156) | 30,0 % | 40,5 % | ×1,9 |
| case-4 (photo) | **190** | 38,9 % | 41,0 % (138) | 60,7 % | **81,4 %** | +13,6 % |
| exemple (crayon, CC BY 4.0) | 255 | 76 421 px | — | — | — | **309 909 px (×4)** |

- Un **seuil fixe** plus clair (180 ou 200) avale le papier gris d'une photo : 81 % de case-4.
- **Otsu** ne change presque rien (+0 à +5 points) : il coupe entre le noir et le papier, pas entre le
  papier et un trait clair.
- La règle **« plus sombre que 128, ou plus sombre de 40 niveaux que le fond local »** rend le texte, les
  lignes de vitesse et les hachures du nez de case-4, et les traits clairs de l'exemple. Sur l'exemple,
  128 ne gardait qu'**un trait sur quatre** d'un dessin au crayon. Sur case-3, elle prend aussi le grain de
  la trame de la veste, qui est bien de l'encre.
- **Le fond local seul ne suffit pas** : la fermeture par un disque de 31 px n'efface pas un aplat plus
  large que lui (Itachi : fond − gris > 40 sur 29 % de la case, contre 33 % sous 128). D'où l'union des deux
  seuils.
- **Les analyses existantes couvrent déjà la nouvelle encre** : 0 px non dessiné sur l'exemple, Goku et
  case-4 ; 73 px sur Itachi, 3 sur case-3 (encre hors de toute zone). La règle ne casse donc pas les
  analyses.

**Rendu** (recadrage des yeux de case-4, agrandi 4 fois) : le masque binaire à 128 perd le nez et les
lèvres et montre des escaliers. Le masque de la nouvelle règle les rend, toujours en escaliers. Peindre
chaque pixel avec la noirceur du modèle donne un trait continu, au bord adouci, plus proche d'un crayon,
sans ajouter un seul pixel au masque.

**Taille des éléments** (pixels d'encre de l'étape) : Sasuke 83 393 px, alors que la médiane des parties
d'Itachi est de 1 053 px. Les textes de Goku : 46 026 px et 33 358 px, pour une médiane de 2 944 px.
Un seuil de taille ne marcherait pas, car les parties qui portent un grand aplat montent jusqu'à
56 000 px et plus. Le découpage doit venir de l'analyse.

## 3. Décisions (skill `decide`, attributs de technical.md §1.1)

**D1. Ce qui compte comme encre : encre = gris < 128, ou fond local − gris > 40** (REQ-145).
Options écartées : un seuil fixe de 180 à 200 (prend le papier d'une photo) ; Otsu (ne prend pas les traits
clairs) ; deux couches, « encre » et « traits clairs » (une phase et un compteur de plus pour le même résultat).
Ce qui a pesé :
- **Exactitude** (rang 1) : « toute l'encre de la case » doit inclure ce que l'œil voit comme un trait.
- **Coût de réalisation** (rang 3) : une ligne de plus dans `calculer_couches`, et une seule définition de
  l'encre pour tout le moteur.

Pré-mortem : si, dans six mois, une photo au papier taché fait compter des taches comme encre, la cause
sera le seuil de 40 ou le disque de 31 px. Ce sont des constantes nommées, et M4.19 les éprouve sur quatre
nouvelles cases.

**D2. Découper un gros élément : des parties déclarées par l'analyse** (REQ-147).
Options écartées :
- une découpe automatique par le moteur (composantes, lignes) : ses étapes n'ont pas de sens pour un
  amateur, et l'analyse ne peut pas en écrire le « pourquoi » ;
- ne rien changer au moteur et demander des éléments plus petits dans la consigne. C'est l'option la plus
  simple, mais elle multiplierait les finitions (D3), perdrait l'objet (« Sasuke ») et ne refuserait
  rien.

Ce qui a pesé :
- **Exactitude** : le refus d'une partie oubliée (comme REQ-63) garde chaque pixel dans une étape.
- **Coût de réalisation** : le mécanisme est celui des parties du personnage, déjà écrit et testé.

Pré-mortem : la consigne pourrait ne pas obtenir des parties assez petites. La grille §3.5 rend fausse une
étape trop grosse, et M4.19 le mesure.

**D3. « Le reste de la case » : une finition par élément, « Repasser et noircir : <titre> »** (REQ-148).
Options écartées :
- des groupes déclarés par l'analyse : un champ de plus, et la charge revient dès que l'analyse groupe
  large ;
- garder deux étapes communes : c'est ce qui a échoué.

Ce qui a pesé :
- **Exactitude** : le texte noirci en partie au croquis de Goku se finit dans l'étape qui le nomme.
- **Coût de réalisation** : une étape par élément remplace deux étapes, sans champ nouveau.

Un élément fait seulement de hachures (trame de points) n'a pas de finition, pour éviter une étape vide.

**D4. Ce qui entre dans la correction** :
- **Grille des éléments et du rendu final** (04-grille.md §3.5) : indispensable, sinon la porte ne note pas
  ce qu'elle juge. Elle est fixée avant la nouvelle mesure.
- **Rendu avec la noirceur du modèle** (REQ-146) : peu de code (`paint`), et il répond à la remarque de
  Grégory sur les quatre cases (« formes pixelisées »). La vectorisation du trait est écartée : coût et
  résultat incertains, et un pixel ajouté contredirait REQ-13.
- **Consigne par défaut par type** (REQ-149) : sans elle, une bulle ou une trame peuvent rester sans aide
  (case-3, Itachi). La consigne de M4.17 demande aussi un texte, mais rien ne l'imposerait.
- **Prétraitement recalé (texte sans bulle, bulle ouverte) : reporté**. Il ne change pas la fidélité : les
  quatre analyses ont déclaré leurs textes sans lui. Il pèse sur le nombre de tours, donc sur le coût, que
  mesure M5. Il est noté en risque.
- **La progression des aplats sur Itachi** (une chevelure noircie en deux fois) : la grille §3.5 la juge ;
  aucune ligne de moteur n'est prévue sans un cas précis.

## 4. Fichiers

| Fichier proposé | Remplace | Changement |
|---|---|---|
| `docs/requirements.md` | idem | REQ-145 à REQ-149, après REQ-65 |
| `docs/specs/product.md` | idem | §2 liste M2 ; parcours §3.6, point 3 ; CA-145 à CA-149 |
| `docs/specs/technical.md` | idem | §4.7 : « Phases » revue ; puces « Parties d'un élément », « Consigne par défaut » (tableau), « Encre », « Rendu » |
| `CONTEXT.md` | idem | « Encre » redéfinie ; « Fond local », « Partie d'élément », « Finition d'un élément » ; « Zone à omettre » sans « proposé » |
| `docs/cadrage/04-grille.md` | idem | §3.5 éléments et rendu final ; fiche de notation complétée |
| `plan.json` | `docs/plan/plan.json` | M4.10 `done` ; M4.12 à M4.20 ajoutées avant M5 |
| `progress/M4.10.md` | `docs/plan/progress/M4.10.md` (nouveau) | La note de la porte |

`docs/plan/checkpoints/V.md` §7 (décisions de Grégory) est déjà dans le dépôt, avec cette proposition.

## 5. Plan

| Ligne | Message | Exigences |
|---|---|---|
| M4.12 | `feat: count light strokes as ink against the local paper` | REQ-145 ; images de l'exemple revues par Grégory (G3) |
| M4.13 | `feat: paint each drawn pixel with the darkness of the model` | REQ-146 ; images revues (G3) |
| M4.14 | `feat: split an element into parts, one sketch step each` | REQ-147 |
| M4.15 | `feat: finish each element in its own step` | REQ-148 |
| M4.16 | `feat: show the default pencil advice of an element's type` | REQ-149 |
| M4.17 | `docs: describe element parts and finishing in the analysis format` | REQ-16 appliquée |
| M4.18 | `chore: copy the corrected engine into the analysis folder` | humain, porte AP |
| M4.19 | `docs: score whole-case fidelity again on four cases` | humain, porte AQ |
| M4.20 | `docs: close the M2 gate after correction` | humain, porte AR, `V2.md` |

M5.1 suit M4.20 : rien de M5 ne démarre avant la nouvelle porte. Pour M4.19, la proposition prend Itachi
complet, une case de Goku **avec bulles** et deux cases tirées par la règle de 04-grille.md §1, dont au moins
deux avec des bulles fermées (V.md réserve 3).

Contrôlé dans une copie de travail jetable :
- `plan-check` → « ✔ plan ok — 56/109 lines done » ;
- `requirements-check` → « ✔ requirements: 55 cited requirement(s) defined and covered by named tests » ;
- `lanes.mjs ready` → M4.12.

## 6. Ce que la proposition ne change pas

- REQ-13 (aucun pixel ajouté) : les masques gardent leur définition, seule leur peinture change.
- REQ-60 à REQ-65, REQ-144 et leurs cas d'acceptation : la case de test entière, noir sur blanc, garde
  ses 9 736 px.
- Le personnage principal, ses étapes 00 à 07, ses parties, ses lignes de séparation.
- Le seuil de 128 pour les grands aplats, la taille minimale d'un aplat (250 px) et des hachures (22 px).

## 7. Adoption (dans ton terminal)

```sh
cd ~/pas-a-pas-manga
P=docs/plan/proposals/2026-12-10/correction-m2
cp $P/docs/requirements.md docs/requirements.md
cp $P/docs/specs/product.md $P/docs/specs/technical.md docs/specs/
cp $P/CONTEXT.md CONTEXT.md
cp $P/docs/cadrage/04-grille.md docs/cadrage/04-grille.md
cp $P/plan.json docs/plan/plan.json
cp $P/progress/M4.10.md docs/plan/progress/M4.10.md
export HARNESS_HUMAN=1 HARNESS_PLAN_EDIT=1 HARNESS_HUMAN_GATE=V
node scripts/harness/verify.mjs
git add CONTEXT.md docs/requirements.md docs/specs docs/cadrage/04-grille.md docs/plan
git commit -F - <<'MSG'
docs: close the M2 gate

Porte M2 échouée : critères tenus à la lettre, mais traits clairs perdus sous le seuil de 128, étapes des
éléments non notées et trop grosses, cases hors de la règle de choix (V.md). Correction avant M5 :
REQ-145 à REQ-149, grille §3.5, lignes M4.12 à M4.20.
Decision: options écartées dans docs/plan/proposals/2026-12-10/correction-m2/plan.md.

Plan: M4.10
MSG
unset HARNESS_HUMAN HARNESS_PLAN_EDIT HARNESS_HUMAN_GATE
git push
```
