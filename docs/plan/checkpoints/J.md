# Checkpoint J — clôture du jalon M1 (appétit 1 : outils de la preuve)

Préparé le 2026-12-02 par l'agent (skill close-milestone), à relire par Grégory.
Plage relue : `fd8bdf4..fe292f2` (du plan de M1 adopté au dernier commit), 31 commits.
Ligne du plan : M1.26 (`humanGate: J`). Seul Grégory la passe à `done`.

## 1. Ce que le jalon a livré

| Ligne | Livré | État |
|---|---|---|
| M1.1 | Forminit et GoatCounter créés ; offre, hébergement (AWS Irlande), point d'envoi, code de site relevés avec sources | done (humain, B) |
| M1.2 | Format des journaux de Claude Code relevé sur le poste : tous les champs de technical.md §4.2 confirmés | done (humain, C) |
| M1.3 | `pas_a_pas.cout` : valorisation des requêtes d'un journal, table des tarifs datée et sourcée | done |
| M1.4 | Commande `pas-a-pas-cout <dossier_analyse>…` : sessions et sous-agents, médiane, arrêts nommés | done |
| M1.5 | Moteur et outils copiés dans `src/pas_a_pas/moteur/`, 17 tests de caractérisation | done |
| M1.6 | `pas_a_pas.analyse` : cadre, échelle, champ `separations`, refus d'une ligne à moins de deux points | done |
| M1.7 | Découpage des aplats le long des lignes de séparation (`separations.py`) | done |
| M1.8 | Chaque morceau d'aplat va à sa partie ; seuil de 80 px supprimé | done |
| M1.9 | `SCHEMA.md` décrit `separations`, avec exemple lu par un test | done |
| M1.10 | Compteur d'encre non dessinée calculé sur ce que les étapes peignent vraiment | done |
| M1.11 | Étiquette signée `moteur-fige-1` sur 3614c31 ; B1 complet (M1.6 à M1.10 faites) | done (humain, D) |
| M1.12 | Dossier d'analyse modèle `~/analyses/modele/` au moteur figé ; `cleanupPeriodDays` = 365 | done (humain, E) |
| M1.13 | Brouillon du texte de la fausse porte, questions D1 à D13 | done |
| M1.14 | `docs/specs/design.md` adopté (D1 à D3, D7 à D13 tranchées) | done (humain, F) |
| M1.15 | CI : Chromium installé pour pytest-playwright | done (humain, G) |
| M1.16 | `site/` : promesse, prix, « Commander », aveu puis formulaire, aucun paiement, page en français | done |
| M1.17 | Envoi à Forminit avec le canal (`ref` ou `direct`), échange facultatif, prix libre, confirmation | done |
| M1.18 | Refus des envois incomplets, message d'échec (erreur, réseau, 10 s) | done |
| M1.19 | GoatCounter `count.v5.js` avec SRI, sans cookie | done |
| M1.20 | Mention RGPD (Forminit en Irlande, but, suppression au 30 juin 2027) | done |
| M1.21 | A1, A3, B2, B2' faits ; exemple Revoy noté réussi ; 4 étapes dans `site/exemple/` | done (humain, H) |
| M1.22 | Section « Un exemple » avec crédit CC BY 4.0 ; CA-33 testé sur une liste de séries partielle | done |
| M1.23 | Workflow Pages manuel ; page publiée ; visite par `ref=ledevnovice` vue dans GoatCounter | done (humain, I) |
| M1.24 | `pas_a_pas.stabilite` : appariement optimal à deux niveaux, distance en cm, part, « stable » à 80 % | done |
| M1.25 | Commande `pas-a-pas-stabilite <dossier_1> <dossier_2>` | done |
| M1.26 | Ce paquet | todo (humain, J) |

## 2. Preuves

### Portes du dépôt (2026-12-02, sur fe292f2)

- `node scripts/harness/verify.mjs` → `✔ plan`, `✔ requirements`, `✔ guard (staged)`, `✔ project check` ;
  Ruff, mypy strict, pytest **128 passed** (1 avertissement de dépréciation de pytest sur la fixture
  `base_url` de la fausse porte, sans effet aujourd'hui).
- `node scripts/harness/verify.mjs --ci` **sur ce poste** → `✔ plan`, `✔ requirements`, `✔ project check`,
  mais **`✖ harness self-tests`** : 30 échecs, tous à la création des dépôts de test :
  `Load key "~/.ssh/id_ed25519": incorrect passphrase … fatal: failed to write commit object`.
  Cause : `commit.gpgsign = true` dans `~/.gitconfig`, et le banc retire les variables `GIT_*`, donc
  la clé SSH demande sa phrase de passe dans chaque dépôt temporaire. Relancé avec un `HOME` temporaire
  sans signature (le `.gitconfig` ne porte que le nom et l'adresse), sans toucher au code :
  `node --test "scripts/harness/test/*.test.mjs"` → **37 pass, 0 fail**.
- CI sur `main` : run 46881187306 (`verify.mjs --ci`, commit fe292f2) → **success** ; donc la police DejaVu
  (suivi de M1.5) et Chromium (M1.15) sont présents en CI.

### Cinq points que Grégory relit (contenu de M1.26)

1. **Script de coût sur une vraie analyse** : `uv run --frozen pas-a-pas-cout ~/analyses/exemple` → **1,35 $**
   (Opus, aucun refus, 4 min 28 s ; note M1.21). Seule vraie analyse chiffrée à ce jour. Les cases 1 à 5
   restent à faire (B2, B3 ; hors plan).
2. **Moteur figé et lignes de B1** : `git tag -v moteur-fige-1` → signature valide (note M1.11) ; l'étiquette
   pointe sur 3614c31. **M1.6 à M1.10 toutes faites avant le gel**, aucune à retirer ou reporter.
   Le dossier modèle est identique à l'étiquette (`cmp`, 9 fichiers « ok », note M1.12).
3. **Fausse porte publiée** : `curl -fsS https://ledevnovice.github.io/pas-a-pas-manga/ | grep -cF 'lang="fr"'`
   → 1 ; empreinte SHA-256 de la page servie = celle de `site/index.html` à fe292f2
   (`183e7c7f…45ae9d1`) : la page en ligne est celle du dépôt. Run Pages 46880499571 → success.
   Visite GoatCounter du lien `?campaign=fausse-porte&ref=ledevnovice` vue le 2026-12-02 (note M1.23).
   32 tests de bout en bout dans `tests/fausse_porte`.
4. **Script de stabilité** : 9 tests du cœur et 14 du script ; lancement réel sur l'analyse Itachi
   (14 repères) contre sa copie décalée de 7 px → « 100 % (14 paires sur 14) », « stable », code 0 (note M1.25).
   C'est un essai d'outil, **pas la mesure (c) de P1** : la relance de la case 1 au moteur figé est en semaine 5.
5. **Qualité des tests** : chaque ligne de code a vu son rouge ou a été jugée par mutations (toutes tuées,
   sauf deux mutants équivalents notés en M1.7 et M1.24). Chaque ligne de code a eu une relecture au
   contexte neuf : PASS partout, sauf deux BLOCK traités (M1.4 corrigé ; M1.22 tranché par Grégory).

## 3. Décisions prises pendant le jalon

Tirées de `git log fd8bdf4..HEAD --grep "Decision:"`, plus les décisions humaines des notes :

- **Coût** : montants en `Decimal` ; table des tarifs en module Python ; lignes à compteurs nuls écartées
  avant le dédoublonnage ; sous-agents trouvés par le chemin de leur session ; ligne illisible ignorée à la
  recherche, fatale dans les journaux du dossier.
- **Moteur** : QP5 (b), code copié exclu de Ruff ; mypy `ignore_errors` par module pour le code copié ;
  QP6, imports plats, outils dans `outils/` ; `analyse.py` sans import du paquet ; OpenCV plutôt que
  scipy.ndimage dans le module typé ; `Moteur.morceaux` d'abord sans changer l'attribution (M1.7 puis M1.8).
- **Dossier d'analyse** : vérifié par `cmp` fichier par fichier au lieu de `diff -r` ; outils lancés avec
  l'environnement du projet activé.
- **Fausse porte** : D1 à D13 (design.md) ; prix en texte à clavier décimal ; corps JSON en blocs Forminit ;
  e-mail contrôlé par le script (`novalidate`) ; `count.v5.js` versionné avec SRI ; liste des séries de
  CA-33 partielle en attendant les volumes (Grégory) ; publication manuelle seulement (ADR-0005).
- **Stabilité** : coût d'une paire éloignée borné par construction (`1 + min(n1, n2) × plus grande distance`) ;
  scipy importé avec `# type: ignore[import-untyped]` plutôt que `scipy-stubs` ; part affichée par division
  entière, pour ne jamais lire « 80 % » à côté de « instable ».

## 4. Risques ouverts et suites (tirés des notes de progrès)

**Touchent une mesure des portails**
- **CA-33 vérifié en partie** : `tests/fausse_porte/series.txt` ne contient que Pepper&Carrot, Dragon Ball,
  Dragon Ball Z et Naruto. Les séries des 5 volumes (04-grille.md §1) restent à ajouter par Grégory (M1.22).
- **Aucun envoi réel à Forminit n'est noté** : le CORS n'est pas documenté par Forminit (M1.1) et les tests
  simulent le service. Un essai réel depuis la page publiée confirmerait que les inscriptions arrivent, avant la
  diffusion (C2). Le compteur GoatCounter, lui, a été vu en vrai (M1.23).
- **Encre pâle de l'exemple** : le moteur ne compte pas les traits pâles du crayonné (1,7 % de pixels
  sous 128 contre 6,3 % entre 128 et 220) ; « couverture non couverte = 0 » ne porte que sur le trait sombre (M1.21).
  À garder en tête pour le critère (a) de P1.
- **Q6 ouverte** : les journaux ne disent pas si la dernière ligne d'une requête est partielle (M1.2) ; le script
  garde la dernière. Au premier vrai coût, rien n'a contredit, mais rien n'a confirmé non plus.

**Comportements de design.md sans ligne du plan**
- L'état « Envoi en cours » (design.md §2 : champs inactifs, bouton « Envoi en cours… ») n'est pas codé ;
  un double clic peut envoyer deux fois, et Forminit refuse un second envoi sous 5 s par IP (M1.17, M1.18).
- Un prix qui n'est pas un nombre (« abc ») part comme `null` au lieu d'être refusé (design.md §1.9, D13 ; M1.18).

**Petites dettes, sans effet sur la mesure**
- `pas-a-pas-cout` : une erreur de système de fichiers (OSError) finit en trace Python (M1.4) ; une ligne
  `assistant` sans `requestId` arrêterait le calcul sur une `KeyError` (jamais observé, M1.3).
- Une séparation écrite avec `id` au lieu de `nom` s'arrête sur une `KeyError` (refus, pas de faux résultat ; M1.6).
- `couches.py` écarte la première hachure trouvée (comportement hérité fixé par caractérisation, M1.5).
- `count.v5.js` n'a pas les derniers correctifs de GoatCounter (repli de `sendBeacon`, M1.19).
- Pour les cases 1 à 5, écrire la taille réelle de la case dans `SCHEMA.md` du dossier (M1.21).
- Avertissement de dépréciation pytest sur la fixture `base_url` (méthode d'instance à portée session).
- Les auto-tests du harness échouent sur ce poste à cause de la signature SSH des commits (§2).

## 5. Relecture au contexte neuf du jalon entier

Relecteur `reviewer`, skill review-change, sur la sortie de
`node scripts/harness/review-prompt.mjs --line M1.26 --range fd8bdf4..HEAD` (348 Ko, passée par fichier
à cause de sa taille), catégories 1 à 4 seulement. Verdict reproduit sans retouche :

> I reviewed all of milestone M1 (fd8bdf4..HEAD) for checkpoint J, reporting only categories 1 to 4. There is one blocking finding: the fake door page differs from `docs/specs/design.md` in two places, and no decision covers either.
>
> Test suite at HEAD: `uv run --frozen pytest -q` gives 128 passed.
>
> **Finding 1 — Spec drift (category 2), touching REQ-39 / decision D13: the price check and the sending state from design.md are missing**
>
> File: `/home/gsaison/pas-a-pas-manga/site/fausse-porte.js`
>
> 1. **"Prix accepté" is never checked.**
>    - design.md §1.6 (row 3) says "0 accepté, négatif refusé".
>    - design.md §1.9 (line 163) requires the refusal « Prix accepté : indiquez un nombre positif ou nul, en euros. », and §2 lets a send through only with « prix valable ».
>    - In the script, the submit handler (line 67 on) checks only missing fields, the e-mail and consent (lines 70 and 78). Then line 39 sends `Number(champs.prix_accepte.value.replace(",", "."))` without any check.
>    - Failing case: enter « abc » with everything else valid and consent ticked. No message appears, and Forminit receives `prix_accepte: null` (`JSON.stringify(NaN)`). With « -5 », Forminit receives -5. The test was to refuse both with that message and send nothing.
>    - Effect: a non-number reaches the sign-ups that portal P4 counts, which goes against the top-ranked quality attribute, exactness (technical.md §1.1).
>
> 2. **The "Envoi en cours" state is missing.**
>    - design.md §2 (line 178) says that during a send the fields and the send button are inactive and the button reads « Envoi en cours… ».
>    - The handler awaits `fetch` (line 85) without disabling anything.
>    - Failing case: two quick clicks on « Envoyer mes précisions » send two POSTs to Forminit. That records a duplicate sign-up, or, because Forminit allows one send per 5 s per IP, gets a 429 on the second. No test exercises this.
>
> Both gaps are written down only as open follow-ups in `/home/gsaison/pas-a-pas-manga/docs/plan/progress/M1.17.md` and `/home/gsaison/pas-a-pas-manga/docs/plan/progress/M1.18.md` (« À planifier ou écarter par Grégory »). Nobody has decided anything, so this is drift without a recorded decision. Grégory can settle it at checkpoint J in one of two ways:
> - add a plan line for the price check and the sending state;
> - or record a decision that drops them from design.md.
>
> Things I checked and that hold:
> - **Cost script:** REQ-01 to REQ-09 (match on `cwd`, sub-agent logs, last line per `requestId`, zero lines ignored, unknown model stops, median, §4.5 errors with nothing on stdout).
> - **Engine:** REQ-10 to REQ-18. The scale rule exists only in `analyse`, and the dependencies `moteur → analyse ← stabilite` match `/home/gsaison/pas-a-pas-manga/src/AGENTS.md`.
> - **Stability:** REQ-40 to REQ-47, including the two-level cost constant, CA-47, the floor on the percentage and the frame display.
> - **Fake door:** the copy matches design.md §1.1 to §1.8 and the §1.9 texts, REQ-33 holds (the series list was decided under QP7), and there are no cookies.
> - **Safety:** no secrets in the repo. The Forminit endpoint is public mode, and the only personal data on the page is the contact address chosen in design.md decision D7. `textContent` is used for every message, and the Pages workflow has its actions pinned and minimal permissions.
>
> BLOCK

Note de l'agent : ce BLOCK porte sur les deux comportements déjà listés au §4 et au point 4 du §6. Le
corriger est une décision de Grégory (une ligne du plan ou une décision qui les retire de design.md), pas un
travail de ce checkpoint.

## 6. Ce que Grégory doit faire ou décider

1. **Relire ce paquet** et les cinq points du §2, puis passer M1.26 à `done` (lui seul).
2. **Décider de la suite du plan** : le plan n'a plus de ligne après M1.26. Le reste de l'appétit 1 est du
   travail humain hors plan (B2 cases 1 et 2, B3, C2 diffusion, B4 notation, B5 relance de la case 1, D2
   kit, C3 échanges, bilan de semaine 6 et tableau de décision). Faut-il un jalon M2 pour le code qui
   reste utile à la mesure (voir point 4) ou rien avant le bilan ?
3. **Compléter `tests/fausse_porte/series.txt`** avec les séries des 5 volumes, dès qu'ils sont figés.
4. **Lever le BLOCK du relecteur (§5) : trancher les deux comportements de design.md sans ligne**
   (« Envoi en cours », refus d'un prix non numérique ou négatif) : les planifier avant la diffusion C2, ou
   les retirer de design.md et l'écrire. Recommandation de l'agent : une ligne de plan avant C2, car un prix
   `null` ou négatif et les doublons faussent le numérateur de P4.
5. **Faire un envoi réel** depuis la page publiée (lien de suivi de test) et vérifier qu'il arrive dans
   Forminit, puis supprimer la réponse de test.
6. **Corriger le poste pour `verify.mjs --ci`** si tu veux le lancer en local : par exemple un agent SSH chargé
   (`ssh-add`) avant les auto-tests, ou ne pas signer dans les dépôts temporaires. Le banc et sa config
   t'appartiennent (`scripts/harness/**`).
7. **Bilan** : à la fin de la semaine 6, appliquer le tableau de décision (03-pitch.md §3) ; P2 n'a pour
   l'instant qu'une mesure (1,35 $, l'exemple).
