# Proposition du 2026-12-10 : CA-64 contre REQ-64, et les textes HTML d'une analyse

Rédigée par l'agent, à qui Grégory a délégué la décision le 2026-12-10 (« je te laisse trancher »). Les
fichiers touchés sont à Grégory (`ownedPaths`) : il relit, puis adopte dans son terminal (§5). Rien n'est en
vigueur avant l'adoption.

## 1. La question

REQ-64, technical.md §4.7 (décision Q8) et la ligne M4.2 refusent « une chaîne qui **commence par**
`data:` ». CA-64 refuse « un texte qui **contient** `data:image/png;base64,` ». M4.2 (0ff30a7) suit REQ-64,
qui l'emporte sur un cas d'acceptation pour le comportement. Conséquence relevée par la relecture : le
texte HTML `<img src="data:image/png;base64,…">` est accepté.

## 2. Ce que montrent les faits

Essai sur le code de M4.2 et sur `html.parser` (bibliothèque standard), qui décode les entités comme le
navigateur :

| Texte d'un élément | M4.2 (« commence par ») | « contient `data:` » | Ce que lit l'analyseur HTML |
|---|---|---|---|
| `data:image/png;base64,AAAA` | refusé | refusé | — |
| `<img src="data:image/png;base64,AAAA">` | **accepté** | refusé | `img`, `src="data:…"` |
| `<img src="&#100;ata:image/png;base64,AAAA">` | **accepté** | **accepté** | `img`, `src="data:…"` |
| `<img src=" DATA:image/png;base64,AAAA">` | **accepté** | **accepté** | `img`, `src=" DATA:…"` |
| `<img src="https://exemple.org/case.png">` | **accepté** | **accepté** | `img`, `src="https://…"` |
| `<p>… data: n'apparaît jamais ici</p>` | accepté | **refusé à tort** | `p` |

Autres faits :
- les analyses d'Itachi et d'exemple n'emploient, dans toutes leurs chaînes, que `ul` (49), `li` (149) et
  `b` (34), et aucun attribut ;
- `SCHEMA.md` annonce déjà « du HTML simple (`<ul><li>`, `<b>`, `<p>`) » ;
- `construire.py` insère `texte` et `pourquoi` tels quels dans la page ; la page livrée (M7.6) « demande
  l'analyse » et en affiche les textes, sans règle d'affichage écrite ;
- les textes viennent du modèle, qui lit **la case de l'acheteur** : un texte écrit dans l'image peut
  orienter ce que le modèle écrit (injection d'instructions).

## 3. Options

| Option | Pour | Contre |
|---|---|---|
| A. Aligner CA-64 sur REQ-64 (« commence par »), rien d'autre | Aucun code ; le cas d'un champ qui vaut une image reste refusé | L'image dans un texte HTML passe, ainsi que l'image distante, le lien et le script |
| B. Aligner REQ-64 sur CA-64 (« contient `data:` ») | Une ligne de code | Contourné par une entité (`&#100;ata:`) ou la casse (`DATA:`), ce qui est une **liste noire** ; refuse à tort un texte qui parle de `data:` ; laisse passer l'image distante et le script |
| C. **A, plus une liste blanche des balises** : `p`, `ul`, `li`, `b`, sans attribut, dans toute chaîne (REQ-144) | Refuse l'image, quelle que soit son écriture, l'image distante, le lien et le script ; aucune fausse alerte sur les analyses réelles ; bibliothèque standard, aucune dépendance | Une règle et une ligne de plan de plus (environ 30 lignes et leurs tests) |
| D. Assainir le HTML (nh3) au lieu de refuser | Outil reconnu (bleach est déprécié depuis le 2023-01-23) | Dépendance nouvelle ; corrige en silence au lieu de dire au modèle quoi corriger, alors que la boucle d'analyse vit du refus (§4.7 : « le modèle reçoit le refus et corrige ») |

## 4. Décision : option C

- **CA-64** dit « commence par », comme REQ-64, Q8 et le code. REQ-64 garde son rôle : un **champ** dont la
  valeur est une image ou un fichier encodé.
- **REQ-144** et **CA-144** (nouvelles) : une chaîne de l'analyse ne contient que `p`, `ul`, `li` et `b`,
  sans attribut ; sinon le moteur refuse, en nommant la balise ou l'attribut. La règle vaut avec ou sans
  `elements` : les analyses existantes la respectent déjà.
- **technical.md §4.7** : puce « Textes HTML ».
- **Plan** : ligne **M4.11** (`feat: refuse HTML tags outside the format in analysis texts`), placée juste
  après M4.2 ; M4.3 l'attend.

Ce qui a pesé, dans l'ordre des attributs classés (technical.md §1.1) :
1. **Exactitude** : une analyse refusée doit l'être quelle que soit l'écriture. Une liste blanche refuse
   par défaut ce qu'on n'a pas prévu ; une liste noire de motifs se contourne par l'encodage ou la casse
   (OWASP, MDN, CWE-184 ; essai du §2). Juger le texte **après** l'analyse HTML, et non sa forme brute,
   évite le décalage entre le filtre et le navigateur.
2. **Coût par analyse** : rien ; le refus nommé suit le chemin de REQ-64, que la boucle sait corriger.
3. **Coût de réalisation** : bibliothèque standard, une règle courte, aucune dépendance (pas de « ask first »).
4. **Risque juridique** : une image dans un texte serait une reproduction hors de la politique des images
   d'étape (ADR-0014 : 30 jours, sous le lien de la commande) ; l'analyse, elle, reste deux ans.

Option écartée en connaissance de cause : B (contournable et fausses alertes), D (dépendance, correction
silencieuse). La défense à l'affichage (échapper ou assainir dans la page livrée, en-tête CSP) reste utile
en profondeur ; elle relève de M7.6, pas de cette décision.

Pré-mortem : « dans six mois, la liste blanche gêne ». Cas probable : la consigne veut une liste numérotée
ou de l'italique. Il suffit d'ajouter `ol` ou `i` à REQ-144 et à `SCHEMA.md` ; le refus nommé dit
exactement quelle balise manque.

## 5. Fichiers

| Fichier proposé | Remplace | Changement |
|---|---|---|
| `docs/requirements.md` | idem | REQ-144 ajoutée après REQ-64 |
| `docs/specs/product.md` | idem | CA-64 : « commence par » ; CA-144 ajouté |
| `docs/specs/technical.md` | idem | §4.7 : puce « Textes HTML (REQ-144) » |
| `plan.json` | `docs/plan/plan.json` | Ligne M4.11 après M4.2 |

Contrôlé dans une copie de travail jetable : `plan-check` → « plan ok — 48/100 lines done » ;
`requirements-check` → « 49 cited requirement(s) defined and covered by named tests » ; `lanes.mjs ready`
→ M4.11.

## 6. Adoption (dans ton terminal)

```sh
cd ~/pas-a-pas-manga
P=docs/plan/proposals/2026-12-10/textes-html
cp $P/docs/specs/technical.md $P/docs/specs/product.md docs/specs/
cp $P/docs/requirements.md docs/requirements.md
cp $P/plan.json docs/plan/plan.json
git add docs/specs docs/requirements.md docs/plan
export HARNESS_HUMAN=1 HARNESS_PLAN_EDIT=1
node scripts/harness/verify.mjs
git commit -F - <<'MSG'
docs: decide which HTML an analysis text may hold

CA-64 suit REQ-64 (« commence par data: ») ; REQ-144 et CA-144 : liste blanche des balises des textes
(p, ul, li, b, sans attribut), une image, un lien ou un script dans un texte est refusé. Ligne M4.11.
Decision: options écartées dans docs/plan/proposals/2026-12-10/textes-html/plan.md.

Plan: M4.11
MSG
unset HARNESS_HUMAN HARNESS_PLAN_EDIT
git push
```

## Sources

- OWASP, [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), « Allowlist vs Denylist ».
- MDN, [Input validation](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Input_validation) : une liste blanche refuse par défaut ce que l'auteur n'a pas prévu.
- MITRE, [CWE-184 Incomplete List of Disallowed Inputs](https://cwe.mitre.org/data/definitions/184.html).
- [bleach](https://pypi.python.org/pypi/bleach), déprécié le 2023-01-23 ; [nh3](https://github.com/messense/nh3/blob/main/docs/index.rst), liaison Python d'ammonia.
- Essai de l'agent du 2026-12-10 (§2), sur `pas_a_pas.analyse` à 0ff30a7 et `html.parser` de Python 3.14.
