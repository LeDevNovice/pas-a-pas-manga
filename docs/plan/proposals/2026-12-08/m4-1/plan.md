# Proposition du 2026-12-08 : M4.1, ordre des éléments (Q7) et zones grossières (Q8)

Rédigée par l'agent d'après les réponses de Grégory du 2026-12-08. Grégory la relit, puis l'adopte dans
son terminal (§4). Rien n'est en vigueur avant l'adoption.

## 1. Décisions

| Question | Décision | Écartées |
|---|---|---|
| Q7 — qui fixe l'ordre | **L'analyse le déclare** dans `sequence_croquis` ; un élément absent de la séquence fait refuser l'analyse | Ordre imposé par type (faux sur certaines cases : bulle sur un visage) ; ordre déclaré mais borné par des règles du moteur (règles et refus en plus) |
| Q7 — place dans les phases | **Croquis à sa place, puis phases communes** : « Repasser le trait : le reste de la case », « Les aplats : le reste de la case », hachures ; `outil`, `texte`, `pourquoi` facultatifs | Une seule étape finale par élément (pas de croquis, partie trop grosse, principe 11) ; autres personnages construits comme le principal (coût d'analyse, hors de M4) |
| Q7 — chevauchement | **Personnage principal d'abord, puis ordre de `elements`** (règle des parties) | La plus petite zone gagne (règle différente des parties) ; ordre de la liste seul (une bulle grossière volerait les cheveux) |
| Q8 — limite de points | **Aucune limite chiffrée**, relevé en M4.9, coût jugé en M5 | Limite large de 200 points (pour un cas jamais observé) ; limite stricte de 30 points (aurait refusé Itachi, 112 points) |

Ce qui a pesé :
- depuis le repli de M1 (ADR-0014), le service livre l'encre, et la raison juridique des zones grossières
  est tombée ;
- REQ-64 refuse déjà les masques et le `data:` ;
- le plafond d'analyse (REQ-74) borne déjà le coût.

## 2. Fichiers

| Fichier proposé | Remplace | Changement |
|---|---|---|
| `docs/specs/technical.md` | idem | §4.7 : exemple avec les champs facultatifs ; règles « Ordre », « Phases », « Chevauchement », « Zones grossières » ; plus de renvoi à Q7 ni Q8 |
| `docs/requirements.md` | idem | REQ-63 : refus d'un élément absent de l'ordre ; sources de REQ-63 et REQ-64 |
| `docs/specs/product.md` | idem | CA-63 : cas du `tr1` manquant, refus qui le nomme |
| `questions.md` | `docs/plan/proposals/2026-12-02/appetit-2/questions.md` | Q7 et Q8 marquées tranchées |
| `plan.json` | `docs/plan/plan.json` | M4.1 `done` ; M4.2, M4.3 et M4.4 précisées selon ces décisions |
| `progress/M4.1.md` | `docs/plan/progress/M4.1.md` (nouveau) | La note de la ligne |

Contrôlé dans une copie de travail jetable : `plan-check` et `requirements-check` passent (§4).

## 3. Ce qui ne change pas

Le format reste compatible : une analyse sans `elements` se lit comme avant. Les étapes 00 à 07 ne portent
que sur le personnage principal. La règle « `a_omettre` ne retire plus d'encre avec `elements` » est
inchangée.

## 4. Adoption (dans ton terminal)

```sh
cd ~/pas-a-pas-manga
P=docs/plan/proposals/2026-12-08/m4-1
cp $P/docs/specs/technical.md $P/docs/specs/product.md docs/specs/
cp $P/docs/requirements.md docs/requirements.md
cp $P/questions.md docs/plan/proposals/2026-12-02/appetit-2/questions.md
cp $P/plan.json docs/plan/plan.json
cp $P/progress/M4.1.md docs/plan/progress/M4.1.md
git add docs/specs docs/requirements.md docs/plan
export HARNESS_HUMAN=1 HARNESS_PLAN_EDIT=1 HARNESS_HUMAN_GATE=S
node scripts/harness/verify.mjs
git commit -F - <<'MSG'
docs: decide how elements are ordered and how coarse their zones are

Q7 : ordre déclaré par l'analyse, croquis à sa place puis phases communes, principal d'abord au
chevauchement ; élément absent de la séquence refusé (REQ-63, CA-63). Q8 : aucune limite chiffrée.
Decision: options écartées dans docs/plan/proposals/2026-12-08/m4-1/plan.md.

Plan: M4.1
MSG
unset HARNESS_HUMAN HARNESS_PLAN_EDIT HARNESS_HUMAN_GATE
git push
```
