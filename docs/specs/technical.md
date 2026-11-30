# Spécification technique — appétit 1, lots A4, B1, C1, B5

> Brouillon proposé le 2026-11-30, tranché avec Grégory le même jour. L'agent lit la section 1 pour
> tout choix ouvert (skill `decide`). Chaque choix porte sa source : `(source : …)`.

## 1. Attributs de qualité

### 1.1 Classés (un attribut plus haut l'emporte sur n'importe quel nombre d'attributs plus bas)

Le classement appartient à Grégory ; proposé à partir du matériau, il l'a adopté (source : conversation 2026-11-30).

1. **Exactitude** : le pas-à-pas ne dessine que l'encre de la case et la dessine toute ; les chiffres
   des portails (coût, stabilité, visites, inscriptions) sont justes ou s'arrêtent en erreur plutôt que
   d'être faux (source : docs/cadrage/03-pitch.md §3 « Le principe » et portails P1, P2, P4).
2. **Coût de réalisation** : chaque lot tient dans ses heures — A4 2 h (avec la préparation du
   dossier), B1 5 h, C1 3 h, B5 1 h (source : docs/cadrage/03-pitch.md §2). À exactitude égale, l'option
   la plus simple gagne.
3. **Maintenabilité** : un seul langage, des tests nommés par exigence, des modules profonds
   (source : AGENTS.md ; docs/adr/0002-agent-harness.md).
4. **Réversibilité** : aucun choix de ce lot n'engage l'appétit 2 (source : docs/cadrage/03-pitch.md §6, « sans engagement »).

La performance n'est pas classée : aucun chiffre du matériau ne la contraint pour ces lots.

### 1.2 Contraintes dures (jamais échangées)

- **Argent** : 0 € en plus de l'abonnement Claude Pro ; plafond absolu de 20 € de crédits d'usage,
  seulement si les limites de Pro bloquent une analyse (source : docs/cadrage/03-pitch.md §2).
- **Temps** : 30 h sur 6 semaines ; B1 limité à 5 h, puis moteur figé, fini ou non (source : docs/cadrage/03-pitch.md §2).
- **Droit d'auteur** : aucune case protégée ni page tirée d'une case protégée dans le dépôt public, la
  fausse porte ou les messages. Les données de test sont synthétiques ou sous licence libre
  (source : docs/cadrage/03-pitch.md §5 no-go 3 ; dépôt public, conversation 2026-11-29).
- **Pas d'argent encaissé, pas de serveur** : ni paiement, ni clé d'API, ni nom de domaine, ni
  publicité payante, ni serveur, ni Stripe (source : docs/cadrage/03-pitch.md §5 no-gos 1, 4, 5).
- **Vie privée** : consentement explicite, but limité, suppression des e-mails au plus tard 6 mois
  après le bilan, mesure d'audience sans cookie (source : docs/cadrage/03-pitch.md §3 « RGPD »).
- **Où tournent les analyses** : dans le Claude Code de Grégory, sur son abonnement Pro, pour son
  usage individuel (source : docs/cadrage/03-pitch.md §3 ; docs/cadrage/02-recherche.md R10 §1).
- **Paternité** : commits et fichiers portent la seule identité de Grégory, sans mention d'agent
  (source : AGENTS.md « Paternité des commits ») ; commits signés (source : conversation 2026-11-29).

## 2. Architecture

Adoptée par Grégory (source : conversation 2026-11-30).

Un paquet Python unique, `pas_a_pas`, dans `src/`, et une page statique dans `site/`
(ADR-0003, ADR-0005). Cœur fonctionnel pur, effets aux bords : les fonctions qui calculent (découpage,
attribution, valorisation, médiane, appariement) ne lisent ni fichier ni horloge ; les points d'entrée
en ligne de commande lisent les fichiers, appellent le cœur et écrivent le résultat.

| Module | Responsabilité | Dépend de |
|---|---|---|
| `pas_a_pas.analyse` | Lire et valider une analyse ; cadre et échelle (px → cm) | — |
| `pas_a_pas.moteur` | Couches de la case, parties, aplats, lignes de séparation, étapes, page du pas-à-pas, nombre de pixels d'encre non dessinés | `analyse` |
| `pas_a_pas.cout` | Journaux de Claude Code → requêtes → coût estimé ; table des tarifs ; médiane | — |
| `pas_a_pas.stabilite` | Appariement des repères, distances, conclusion | `analyse` |
| `site/` (HTML, CSS, JS) | La fausse porte | — (aucun code Python) |

Sens des dépendances : `moteur → analyse ← stabilite` ; `cout` et `site/` sont indépendants. La règle
d'échelle (px → cm) n'existe qu'à un endroit, `analyse`, pour que le moteur et le script de stabilité
ne divergent pas.

**Le moteur entre dans `src/`.** Il vit aujourd'hui dans `docs/cadrage/test-aveugle-itachi/outils/`,
qui reste l'archive du test, avec les outils que l'IA appelle depuis le dossier d'analyse
(`couches.py`, `mesurer.py`, `grille.py`, `verifier.py`, `construire.py`, qui importent `moteur`)
(source : docs/cadrage/test-aveugle-itachi/PRINCIPES.md règle 5 ; docs/cadrage/03-pitch.md §3, réutilisés
« tels quels »). Ordre : d'abord copier le moteur **et ces outils** dans le paquet, sans changer
leur comportement ni leur interface en ligne de commande, et les fixer par des tests de caractérisation
sur une case synthétique (y compris les seuils de 250 et 80 px), dans un commit `refactor:` séparé ;
ensuite seulement B1. Ce commit se compte à part, avant les 5 h de B1, sur les heures facultatives de la
semaine 2. Le code hérité est exempté du mode strict de mypy par un réglage par module ; son typage et
le passage aux noms du glossaire viennent plus tard (source : conversation 2026-11-30).

Le dossier d'analyse (assemblé hors de ce périmètre) reçoit la case, la consigne, les principes, la
description du format (REQ-16) et une copie des outils et du moteur. Préparé en semaine 1 (A4), il doit
recevoir le moteur figé après B1, avant la première analyse de la semaine 3 (source : conversation
2026-11-30 ; docs/cadrage/03-pitch.md §2 A4, B1, B2).

Les règles par couche pour l'agent iront dans `src/AGENTS.md`, à réécrire pour Python (fichier détenu par Grégory).

## 3. Pile

| Choix | ADR |
|---|---|
| Python pour le moteur et les scripts ; retrait du profil TypeScript | ADR-0003 |
| Python 3.14, uv, Ruff, mypy strict, pytest, pytest-playwright | ADR-0004 |
| Fausse porte statique sans étape de construction, sur GitHub Pages | ADR-0005 |
| Mesure d'audience GoatCounter, canal par paramètre d'URL | ADR-0006 |
| Service de formulaire Forminit (UE), à revérifier en A2 | ADR-0007 |

## 4. Données et interfaces

### 4.1 Lignes de séparation dans l'analyse (B1)

Ajout au format d'analyse (`SCHEMA.md` du dossier d'analyse), compatible avec les analyses existantes
(un champ absent = aucune ligne) (source : conversation 2026-11-30) :

```json
"separations": [
  {"nom": "nuque", "points": [[100, 20], [100, 80]]}
]
```

- Coordonnées en pixels de la case, comme le reste de l'analyse (source : docs/cadrage/test-aveugle-itachi/SCHEMA.md).
- Une ligne est une polyligne ouverte d'au moins deux points (REQ-15).
- Le tracé fait 1 px de large, en connexité 4 : un tracé en connexité 4 sépare des composantes
  comptées en connexité 8, ce qu'un trait diagonal en connexité 8 ne fait pas (source : conversation 2026-11-30 ; l'IA du test
  Itachi avait tracé à la main des polygones séparateurs de 2 à 3 px de large, source : docs/cadrage/test-aveugle-itachi/README.md). Une
  largeur fixe rend les cas d'acceptation exacts (CA-10, CA-17).
- Les pixels d'encre sous la ligne vont au morceau voisin le plus proche, au plus grand à égalité
  (REQ-12) ; chaque morceau est dessiné, quelle que soit sa taille (REQ-17), alors que le moteur actuel
  écarte les morceaux de moins de 80 px.
- L'ancienne façon de faire (petits polygones dans `a_omettre`) reste lisible. Elle retire en silence
  l'encre de ces polygones du personnage, puisque `a_omettre` en est exclu par définition : c'est ce que les
  lignes de séparation remplacent.

### 4.2 Journaux de Claude Code (A4)

Faits relevés le 2026-11-30, à revérifier sur le poste de Grégory avant d'écrire le script :

- Une session principale est écrite dans `~/.claude/projects/<dossier encodé>/<session>.jsonl` ; ses
  sous-agents dans `~/.claude/projects/<dossier encodé>/<session>/subagents/agent-<id>.jsonl`
  (source : https://skywalking.apache.org/docs/skywalking-ai-sessionizer/next/en/adapters/claude-code/ ;
  https://www.dash0.com/guides/claude-code-logs).
- Les lignes `"type": "assistant"` portent `requestId`, `message.model` et `message.usage` :
  `input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens` et, quand il
  existe, `cache_creation.ephemeral_5m_input_tokens` / `ephemeral_1h_input_tokens`
  (source : https://lin-guanguo.github.io/llm-memory-research/agent-cli/claude-session-file-schema/ ;
  https://github.com/kmcheung12/ccaudit).
- Une requête est écrite sur plusieurs lignes, une par bloc de contenu ; le script garde la dernière
  ligne de chaque `requestId` (REQ-03). Le rapporteur estime que `output_tokens` y reste partiel, jusqu'à
  environ deux fois moins que la réalité (source : https://github.com/anthropics/claude-code/issues/27361).
  Le coût affiché est donc une estimation basse, acceptée telle quelle : le bilan le rappelle à côté de
  P2, surtout si la médiane est proche d'un seuil (source : conversation 2026-11-30).
- Le script retrouve les journaux d'un dossier d'analyse par le champ `cwd` de leurs lignes plutôt
  qu'en recalculant l'encodage du nom de dossier (source : conversation 2026-11-30).
- Sans `cache_creation` détaillé, l'écriture de cache est valorisée au tarif 5 min (source : conversation 2026-11-30).

**Table des tarifs** (REQ-04 à REQ-06 ; source : conversation 2026-11-30) : un fichier versionné dans le dépôt, qui porte une
date, une source et, par identifiant de modèle, les cinq tarifs en $ par million de tokens. Le pitch
valorise tout au prix d'Opus 5.5 ; la table par modèle donne le même résultat quand tout tourne sur
Opus, et un résultat juste si un sous-agent tourne sur un autre modèle. Le premier lancement sur une
vraie analyse dira quels identifiants y figurent (dont d'éventuelles lignes `<synthetic>` sans tokens,
REQ-09) : la table s'enrichit alors, sources à l'appui. Valeurs de départ pour `claude-opus-5-5` :
4 ; 20 ; 0,20 ; 5 ; 8 (source : https://platform.claude.com/docs/en/about-claude/pricing,
relevé par https://www.cloudzero.com/blog/claude-opus-5-pricing/ et https://www.developersdigest.tech/models/claude-opus-5-5).

### 4.3 Inscription envoyée au service de formulaire (C1)

Champs (REQ-23, REQ-24, REQ-27, REQ-39) : `email`, `case_voulue`, `prix_accepte` (nombre en euros), `abonnement_ia`
(`claude` | `chatgpt` | `aucun`), `provenance` (« D'où venez-vous ? », texte libre), `echange_20_min`
(oui/non), `canal` (valeur de `ref`, sinon `direct`), `consentement` (oui). Format exact selon la documentation
de Forminit, revérifiée en A2 (ADR-0007).

### 4.4 Liens de suivi (C1)

`https://<pages>/<chemin>/?campaign=fausse-porte&ref=<canal>`. GoatCounter range `campaign` en nom de
campagne et `ref` en source ; sans source, il prend le référent (source :
https://www.goatcounter.com/help/campaigns). Un canal par communauté retenue en A2, plus `ledevnovice`
pour l'audience de Grégory, comptée à part (source : docs/cadrage/03-pitch.md §3 P4). Sans `ref`,
l'inscription porte `direct` (REQ-37) et la visite le référent : les deux ne se comparent que sur les
liens de suivi, ce qui suffit à P4. Pour P4, une visite est un visiteur unique de GoatCounter, pas une
page vue (source : conversation 2026-11-30).

### 4.5 Erreurs des scripts

Message en français sur la sortie d'erreur, code de sortie différent de 0, aucun chiffre partiel sur la
sortie standard (REQ-06, REQ-07, REQ-15, REQ-45, REQ-47) (source : conversation 2026-11-30).

### 4.6 Appariement des repères (B5)

Assignation optimale (méthode hongroise, `scipy.optimize.linear_sum_assignment`, qui accepte deux listes
de tailles différentes) sur un coût à deux niveaux : une paire à moins de 0,5 cm coûte sa distance, une
paire plus éloignée coûte une constante supérieure à toute somme possible de distances proches, plus
sa distance. Le nombre de paires proches est ainsi maximisé d'abord, la somme des distances ensuite
(REQ-40, CA-47) (source : conversation 2026-11-30). Échelle : moyenne des deux échelles, pour que le résultat ne dépende pas de
l'ordre des dossiers (REQ-41).

## 5. Stratégie de test

- **Unitaires** (pytest) sur le cœur pur : dédoublonnage des requêtes, valorisation, médiane,
  découpage et attribution des aplats, appariement, conclusion. Un test au moins par exigence, dont le
  titre (première ligne de la docstring) commence par l'identifiant (source : AGENTS.md ; src/AGENTS.md).
- **Caractérisation** du moteur avant B1, sur la case synthétique des cas d'acceptation (§2).
- **Bout en bout** de la fausse porte avec pytest-playwright sur `site/` servi en local ; le service de
  formulaire et GoatCounter sont simulés par interception réseau (`page.route`), jamais appelés pour de vrai.
- **Statique** : Ruff (lint et format), mypy en mode strict.
- **Données** : aucune case protégée dans `tests/` ; des cases synthétiques générées par le test ou
  l'exemple CC BY 4.0 (§1.2).
- **À chaque commit** : `commands.check` = Ruff, mypy, pytest (y compris le bout en bout, quelques
  secondes). Rien de nocturne.

Changements du harnais que cela demande à Grégory (fichiers qui lui appartiennent ; détail dans ADR-0003) :
`tests.dirs`, `tests.filePattern` (`test_*.py`), `tests.titlePattern` (docstring de pytest),
`tests.skipPatterns` (ceux de pytest, déjà prévus par le modèle craft-harness pour le profil `none`),
`commands.check`, `commands.precommit`, `thresholds.files` (`pyproject.toml`), et la CI (installer uv).

## 6. Exploitation

- **Figer le moteur** : à la fin des 5 h de B1, Grégory pose une étiquette signée `moteur-fige-1` sur le
  commit en cours (source : docs/cadrage/03-pitch.md §2 B1 ; nom : conversation 2026-11-30).
- **Garder les journaux** : Claude Code efface au démarrage les journaux plus vieux que
  `cleanupPeriodDays`, 30 jours par défaut (source : https://simonwillison.net/2025/Oct/22/claude-code-logs/ ;
  https://github.com/anthropics/claude-code/issues/51779). Les analyses ont lieu en semaines 3 à 5 et le
  bilan en semaine 6 : Grégory relève cette valeur dans `~/.claude/settings.json` avant la semaine 3, et
  lance le script de coût juste après chaque analyse (source : conversation 2026-11-30).
- **Publier la fausse porte** : GitHub Pages depuis `site/`, par un workflow que Grégory ajoute et
  déclenche (action humaine : publication) (source : docs/cadrage/03-pitch.md §3 ; ADR-0005).
- **Comptes** : GoatCounter et le service de formulaire sont créés par Grégory ; aucun secret dans le
  dépôt (source : AGENTS.md « Boundaries »).
- **Suppression des e-mails** : tâche datée de Grégory, au plus tard le 30 juin 2027, chez le service
  de formulaire (source : docs/cadrage/03-pitch.md §3 « RGPD » ; date : conversation 2026-11-30).

## 7. Délibérément absent

| Absent | Condition qui le ferait revenir |
|---|---|
| Encaissement, précommande, prix libre, micro-entreprise | Lignes 7 ou 8 du tableau de décision, dans l'appétit 2 (source : docs/cadrage/03-pitch.md §5 no-go 1) |
| Analyse de la case de quelqu'un d'autre | Appétit 2 (no-go 2) |
| Case protégée publiée, ou page tirée d'une case protégée | Une licence (no-go 3) |
| Clé d'API, nom de domaine, avocat, publicité payante | Appétit 2, sur décision de Grégory (no-go 4) |
| Page de commande réelle, serveur, Stripe | Ligne 8 (no-go 5) |
| Distribution du kit | Lignes 2, 6 ou 7 (no-go 6) |
| Points posés à la main, images générées, mineurs, galerie, plusieurs personnages, trames, couleur | Une demande explicite des futurs utilisateurs (no-go 7) |
| Profil TypeScript (pnpm, tsc, Vitest, oxlint, Prettier, dependency-cruiser) | L'appétit 2 choisit TypeScript pour un service web (ADR-0003) (source : conversation 2026-11-30) |
| Reste du vérificateur automatique de P1(a) (repères à 0,2 cm, positions écrites) | Lot à part, spécifié et planifié avant B4, sur les heures facultatives (source : conversation 2026-11-30) |
| Composition dans le navigateur (Pyodide, D1) | Facultatif ; utile seulement pour l'architecture du service (source : docs/cadrage/03-pitch.md §2) |
| Version du moteur inscrite dans le dossier d'analyse et vérifiée par le script de stabilité | Une relance faite avec un autre moteur que le moteur figé (source : conversation 2026-11-30) |
