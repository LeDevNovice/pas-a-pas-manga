# Proposition du 2026-12-08 : repli de M1 (porte R)

Rédigée par l'agent à partir des décisions de Grégory du 2026-12-08 (`docs/plan/checkpoints/R.md` §7).
Grégory la relit, puis l'adopte dans son terminal (§6). Rien n'est en vigueur avant l'adoption.

## 1. Ce qui change, en une phrase

La porte M1 a échoué sur le temps (environ 192 s pour 30 s sur le vivo Y33s). Le service compose donc les
images d'étape au contrôle, les sert sous le lien de la commande et les supprime 30 jours après la
livraison (ADR-0014, qui remplace ADR-0009).

## 2. Fichiers de la proposition

Chaque fichier est la version complète à copier à sa place. Tous sont détenus par Grégory, sauf
`plan.json` et `CONTEXT.md`.

| Fichier proposé | Remplace | Changements |
|---|---|---|
| `docs/adr/0014-encre-composee-par-le-service.md` | (nouveau) | La décision, les options écartées, la mémoire de 1,4 Go, l'instance DEV1-S |
| `docs/adr/0009-recomposition-pyodide.md` | idem | Statut « Superseded by ADR-0014 » |
| `docs/adr/0008-pages-de-vente-et-page-livree-statiques.md` | idem | La page livrée affiche les images du service ; plus de calcul dans Pyodide |
| `docs/adr/README.md` | idem | Statut de 0009, ligne de 0014 |
| `docs/requirements.md` | idem | REQ-50 à 52, 55 à 59 et 82 marquées « retirée », texte gardé ; nouvelles REQ-137 à REQ-143 |
| `docs/specs/product.md` | idem | Parcours §3.8 et §3.9 ; CA retirés marqués ; nouveaux CA-137 à CA-143 ; no-go 1 levé |
| `docs/specs/technical.md` | idem | §1.1 rang 4, §1.2 (le service livre l'encre, jamais la case), §2.1 modules, §3, §4.9, §4.10 retirée, §4.11, nouveau §4.13 images d'étape, §5.1 |
| `CONTEXT.md` | idem | « Images d'étape » ajouté ; « Case redonnée », « Empreinte », « Seuil d'empreinte » retirés ; carte des dépendances |
| `plan.json` | `docs/plan/plan.json` | Voir §3 |
| `progress/M3.12.md` | `docs/plan/progress/M3.12.md` (nouveau) | La note de la porte |

## 3. Plan

- **M3.12** passe à `done` (porte R).
- **Retirées** : M4.6 (composer la case de test dans le navigateur), M6.10 (empreinte), M7.7 (seuil
  d'empreinte, porte AG), M7.8 (case redonnée).
- **M6.11** devient `feat: choose a case and refuse an unusable file` : sans REQ-82 ; la couleur est
  contrôlée par le service à la réception de la case, avant la session de paiement (plus de Pyodide dans
  la page de commande).
- **M7.2** : REQ-137 (les images sont gardées au contrôle, avant la suppression de la case) et la date de
  suppression dans l'e-mail « prêt » (REQ-143).
- **M7.4** : la relecture rapatrie aussi les images ; REQ-141 au remboursement.
- **M7.6** devient `feat: render the steps on the service and deliver them` : REQ-138, REQ-139, REQ-143
  (page), en plus de REQ-53, 54, 124, 132, 134, 135, 93 ; vérifiée par `tests/service` seulement.
- **M7.12** (nouvelle, juste après M7.6) : `feat: delete the step images 30 days after delivery`,
  REQ-140 et REQ-142.
- **M6.17** : la politique de confidentialité donne les 30 jours (REQ-143).
- **M7.11**, **M8.2** : plus de composition sur l'appareil ni de case redonnée.
- **Gardés** : M3.8 et `tests/navigateur` (décision 5 de R.md §7). Les lignes faites M3.9 et M3.10
  citent REQ-50 et REQ-52, qui restent définies et nommées par leurs tests.

Contrôlé dans une copie de travail jetable : `node scripts/harness/plan-check.mjs` → « ✔ plan ok —
46/99 lines done » ; `node scripts/harness/requirements-check.mjs` → « ✔ requirements: 48 cited
requirement(s) defined and covered by named tests ».

## 4. Ce que la proposition ne change pas

- La chaîne Pyodide (`site/livree/`, `tests/navigateur`, `scripts/recuperer_pyodide.py`, l'étape de la
  CI) et l'alignement des versions sur Pyodide 314.0.8.
- REQ-53 et REQ-54 (une étape par écran, impression), la conservation de deux ans de l'analyse
  (REQ-126 à REQ-128), la suppression de la case (REQ-110, REQ-111).
- `design.md` : la page livrée n'y est pas encore décrite. M6.3 la proposera d'après ces exigences.

## 5. À trancher par Grégory avant d'adopter : l'hébergement

Composer une case de 4 000 px demande **1,4 Go** de mémoire au maximum (mesure de l'agent sur le poste, le
2026-12-08). STARDUST1-S (1 Go, environ 3,35 € par mois) ne suffit pas, et un fichier d'échange mettrait
la case sur le disque, ce que §1.2 interdit. DEV1-S (2 Go) coûte **environ 6,55 € par mois** selon
https://www.scaleway.com/fr/tarifs/virtual-instances/ (relevé le 2026-12-08, à revérifier). C'est
au-dessus du poste « hébergement 0 à 5 € » de technical.md §1.2, une contrainte dure.

| Option | Effet |
|---|---|
| **Accepter DEV1-S** et relever le poste à environ 7 € par mois | Le plus simple. Le total de 100 € tient si le médiateur coûte moins que son plafond de 50 € |
| Réduire la mémoire du moteur sous 1 Go | Travail sur le moteur (images pleine taille à chaque étape) avant M7.2, résultat incertain |
| Composer à la demande sur le poste de Grégory | Contraire à « livré en quelques minutes » et à l'absence de route d'administration |

Recommandation de l'agent : accepter DEV1-S et noter le nouveau poste dans technical.md §1.2. La
proposition ne le fait pas : c'est une contrainte dure, à toi de la changer.

## 6. Adoption (dans ton terminal, à cause de la signature des commits)

```sh
cd ~/pas-a-pas-manga
P=docs/plan/proposals/2026-12-08/repli-m1
cp $P/docs/adr/*.md docs/adr/
cp $P/docs/requirements.md docs/requirements.md
cp $P/docs/specs/product.md $P/docs/specs/technical.md docs/specs/
cp $P/CONTEXT.md CONTEXT.md
cp $P/plan.json docs/plan/plan.json
cp $P/progress/M3.12.md docs/plan/progress/M3.12.md
# éventuellement : technical.md §1.2, poste d'hébergement (§5)
node scripts/harness/verify.mjs
git add -A docs CONTEXT.md
HARNESS_HUMAN=1 HARNESS_PLAN_EDIT=1 HARNESS_HUMAN_GATE=R git commit
```

Message de commit (le message prévu de M3.12, mot pour mot) :

```
docs: close the M1 gate

Porte M1 échouée sur le temps (vivo Y33s, ~192 s pour 30 s), identité au pixel tenue.
Repli appliqué : ADR-0014 remplace ADR-0009 ; REQ-137 à REQ-143 ; M4.6, M6.10, M7.7, M7.8 retirées.
Decision: images d'étape servies puis supprimées 30 jours après la livraison ; chaîne Pyodide gardée.

Plan: M3.12
```
