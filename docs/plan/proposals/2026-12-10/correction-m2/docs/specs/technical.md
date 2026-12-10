# Spécification technique — appétit 1 (lots A4, B1, C1, B5) et appétit 2 (vente)

> Appétit 1 : brouillon proposé le 2026-11-30, tranché avec Grégory le même jour. Appétit 2 : brouillon
> proposé le 2026-12-02 (§1, §2.1, §3, §4.7 à §4.12, §5.1, §6.1, §7), à relire et adopter ; repli de M1 appliqué le 2026-12-08 (ADR-0014). L'agent lit la
> section 1 pour tout choix ouvert (skill `decide`). Chaque choix porte sa source : `(source : …)` ;
> `(proposed)` renvoie à `docs/plan/proposals/2026-12-02/appetit-2/questions.md`.

## 1. Attributs de qualité

### 1.1 Classés pour l'appétit 2 (un attribut plus haut l'emporte sur n'importe quel nombre d'attributs plus bas)

Adopté par Grégory (source : conversation 2026-12-02). Remplace le classement de l'appétit 1 (§1.3).

1. **Exactitude** : le pas-à-pas dessine toute l'encre de la case dans le cadre et rien d'autre ; les
   chiffres (coût, empreinte, contrôle automatique) sont justes ou l'opération s'arrête en erreur
   (source : docs/cadrage/appetit-2/03-pitch.md §3 « L'offre », contrôle automatique ; §5 no-go 2).
2. **Coût par analyse** : médiane ≤ 4,5 $ (source : même document, §3 « Les portes », M3 ; équilibre à
   environ 6,7 $ avec 10 % d'échecs, §3 « L'économie »).
3. **Coût de réalisation** : l'attention de Grégory est la vraie limite ; à exactitude et coût égaux,
   l'option la plus simple gagne (source : même document, §2 « Travail » ; §4 piège 7).
4. **Réduction du risque juridique** : la recomposition chez l'acheteur était préférée, pas une condition ;
   porte M1 échouée le 2026-12-08, le service livre l'encre, risque accepté par Grégory (ADR-0014)
   (source : même document, §3 « Le principe », et §6 B5).
5. **Maintenabilité** : un seul langage pour le moteur, des tests nommés par exigence, des modules
   profonds (source : AGENTS.md ; ADR-0003).

La performance n'est classée qu'à travers REQ-52 (30 s sur le téléphone de référence, retirée le 2026-12-08) et la promesse de
livraison (24 h au plus, REQ-105).

### 1.2 Contraintes dures de l'appétit 2 (jamais échangées)

- **Argent** : 100 € au plus avant la première vente, sans avocat ; postes : médiateur ≤ 50 €, domaine
  ~10 €, hébergement 0 à 5 €, crédits d'API ~35 € (~8 analyses) (source :
  docs/cadrage/appetit-2/03-pitch.md §2).
- **Où tournent les analyses** : M1 et M2 dans le Claude Code de Grégory (Pro), sur ses propres volumes ;
  l'API seulement pour M3 et la recette (source : même document, §2).
- **Droit d'auteur** : aucune case protégée dans le dépôt public, la page de vente, le référencement ou
  les messages ; données de test synthétiques ou sous CC BY 4.0 (source : même document, §5 no-go 6 ;
  §1.3 ci-dessous, inchangé).
- **Le service livre l'encre des étapes, jamais la case** : depuis l'échec de la porte M1 (2026-12-08),
  il compose les images d'étape au contrôle et les sert à la seule page livrée de la commande ; il les
  supprime 30 jours après la livraison ou au remboursement, et ne les met dans aucune sauvegarde
  (REQ-137 à REQ-143 ; ADR-0014) (source : même document, §3 « Les portes », repli de M1 ;
  docs/plan/checkpoints/R.md §7).
- **La case ne reste pas sur le service** : supprimée à la fin de l'analyse (REQ-110), à la décision de
  relecture pour les 20 premières commandes (REQ-111), ou à l'expiration d'une session de paiement non
  payée (REQ-92) ; aucune copie dans un stockage d'objets, un journal ou une sauvegarde ; la seule autre
  copie est celle, temporaire, de la relecture sur le poste de Grégory (§2.1, question Q14) (source :
  docs/cadrage/appetit-2/02-recherche.md, conformité ; conversation 2026-12-02 ; (proposed) pour REQ-92
  et la copie de relecture).
- **API** : Opus 5.5 seul, image envoyée une fois en ligne, ni Batch API ni Files API, jamais de
  reformulation après un refus (source : docs/cadrage/appetit-2/02-recherche.md, « Le cache coupe… » ;
  pitch §5 no-go 7).
- **Obligations de vente** : médiateur, CGV et mentions, case non pré-cochée de renoncement reprise sur
  support durable, fonction de rétractation en ligne, confidentialité, registre CNIL, mention IA et
  métadonnée (source : docs/cadrage/appetit-2/02-recherche.md, conformité).
- **Public** : un adulte commande et paie ; aucune donnée d'enfant (source : pitch §2 « Public »).
- **Secrets** : clés de l'API, de Stripe et du service d'e-mail hors du dépôt (source : AGENTS.md
  « Boundaries »).
- **Paternité** : inchangée (§1.3, dernière contrainte).

### 1.3 Appétit 1 — classement et contraintes (historique)

#### Classés (appétit 1) (un attribut plus haut l'emporte sur n'importe quel nombre d'attributs plus bas)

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

#### Contraintes dures (appétit 1) (jamais échangées)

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

### 2.1 Appétit 2 (proposé le 2026-12-02)

Un seul paquet Python, `pas_a_pas`, sert deux endroits : le poste de Grégory (M1 à M3, relecture) et le
service (une instance, ADR-0010), qui compose les images d'étape (ADR-0014). La roue Pyodide de M3.7 et
la page livrée de M3.9 restent comme trace de la porte M1 (ADR-0009, remplacée) ; rien ne s'en sert pour
livrer. Le cœur reste pur ;
les effets (HTTP, base, Stripe, e-mail, API) sont aux bords, derrière des adaptateurs que les tests
remplacent (source : §2 ci-dessus, inchangé ; ADR-0002).

| Module | Responsabilité | Dépend de | Tourne où |
|---|---|---|---|
| `pas_a_pas.analyse` | Format d'analyse v2 (§4.7) : éléments, zones grossières, refus des masques (REQ-64) | — | partout |
| `pas_a_pas.moteur` | Étapes de toute la case (REQ-60 à REQ-63), images d'étape, décompte de l'encre non dessinée ; **aucune lecture de fichier dans le cœur** | `analyse` | poste, service |
| `pas_a_pas.pretraitement` | Bulles, masque du texte, trames, composantes (REQ-65) | — | poste, service |
| `pas_a_pas.boucle` | Boucle d'analyse sur l'API (ADR-0011) : outils du moteur, journal par tour, plafond, délai, refus | `analyse`, `moteur`, `pretraitement`, `cout` | poste, service |
| `pas_a_pas.cout` | + coût d'une analyse de la boucle et médiane (REQ-72, REQ-73) | — | poste, service |
| `pas_a_pas.commande` | États d'une commande et règles de temps (24 h, relecture des 20 premières, deux ans) ; pur, horloge injectée | — | service |
| `pas_a_pas.service` | Application HTTP, adaptateurs Stripe, e-mail, base, file d'analyse, images d'étape (§4.13) | `commande`, `boucle`, `moteur`, `analyse` | service |
| `pas_a_pas.relecture` | Commande locale `pas-a-pas-relecture` : ouvrir, livrer, rembourser (REQ-108, REQ-109) | — (parle au service) | poste |
| `site/` (HTML, CSS, JS) | Page de vente, page de commande, page livrée (affiche les images d'étape servies par le service) | — (parle au service) | navigateur |

Sens des dépendances : sans cycle ; `commande` ne connaît ni HTTP ni Stripe. Les versions de NumPy,
OpenCV, SciPy et Pillow restent alignées sur Pyodide 314.0.8 (M3.4) tant que la chaîne de M3 reste en
place ; les monter ensemble demande de relire `pyodide-lock.json` ou de retirer cette chaîne (décision de
Grégory).

**Relecture locale** (source : conversation 2026-12-02) : `pas-a-pas-relecture ouvrir C-20` rapatrie, par
SSH, la case, l'analyse et les images d'étape de la commande dans un dossier temporaire du poste et ouvre la page livrée en
local ; `livrer` ou `rembourser` appelle le service par SSH, puis efface ce dossier. Aucune route
d'administration n'est exposée sur le web (proposed, question Q14).

## 3. Pile

| Choix | ADR |
|---|---|
| Python pour le moteur et les scripts ; retrait du profil TypeScript | ADR-0003 |
| Python 3.14, uv, Ruff, mypy strict, pytest, pytest-playwright | ADR-0004 |
| Fausse porte statique sans étape de construction, sur GitHub Pages | ADR-0005 (remplacée par ADR-0008 à l'ouverture, proposé) |
| Mesure d'audience GoatCounter, canal par paramètre d'URL | ADR-0006 |
| Service de formulaire Forminit (UE), à revérifier en A2 | ADR-0007 |
| Pages de vente, de commande et livrée : statiques, sans construction, servies par le service sur le nom de domaine | ADR-0008 (proposé) |
| Recomposition dans le navigateur avec Pyodide et le moteur Python | ADR-0009 (remplacée par ADR-0014) |
| Encre des étapes composée par le service, images gardées 30 jours | ADR-0014 (proposé) |
| Service : une petite instance à Paris, un processus Python, SQLite, case en mémoire | ADR-0010 (proposé) |
| Boucle d'analyse écrite à la main sur l'API Messages, SDK `anthropic` | ADR-0011 (proposé) |
| Paiement : Stripe Checkout en direct, renoncement recueilli sur notre page | ADR-0012 (proposé) |
| E-mail transactionnel : Scaleway Transactional Email | ADR-0013 (proposé) |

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

### 4.7 Format d'analyse v2 : les éléments de la case (M2)

Proposé (source : docs/cadrage/appetit-2/01-probleme.md « Fidélité entière » ; recherche, dernière
section, zones grossières ; (proposed) pour la forme). Ajout compatible : une analyse sans `elements` se
lit comme aujourd'hui (le personnage seul).

```json
"elements": [
  {"id": "p2", "type": "personnage", "titre": "Le second personnage", "polygones": [[[x, y], …]],
   "outil": "HB, léger", "texte": "<ul>…</ul>", "pourquoi": "…"},
  {"id": "b1", "type": "bulle", "titre": "La bulle du haut", "polygones": [[[x, y], …]]}
],
"sequence_croquis": ["oeil", "…", "b1", "p2"]
```

- `type` parmi `personnage`, `bulle`, `texte`, `onomatopee`, `decor`, `trame`, `effet`. `outil`, `texte`
  et `pourquoi` sont facultatifs, comme pour une partie : ce sont les consignes de l'étape de l'élément.
- **Ordre (décision Q7, Grégory, 2026-12-08)** : l'analyse le déclare. Les identifiants d'éléments entrent
  dans `sequence_croquis` comme les parties ; leur place dans la séquence fixe l'ordre des étapes
  (REQ-63). Le moteur n'impose aucun ordre par type : le bon ordre dépend de la case (une bulle qui cache
  un visage se place avant lui). La consigne du dossier d'analyse donne un ordre conseillé, et la grille
  juge l'ordre. Un élément déclaré qui manque à `sequence_croquis` fait refuser l'analyse (REQ-63) ;
  dans la boucle, le modèle reçoit le refus et corrige.
- **Phases (décision Q7 ; revues le 2026-12-10, porte M2 échouée)** : un élément suit le chemin d'une
  partie. Son étape de croquis (HB, léger) est à sa place dans la séquence et porte son titre (REQ-62).
  Son étape de croquis montre toute son encre, petits traits compris (une trame faite de points ou de
  traits fins y est donc dessinée sous son titre, REQ-62) ; ses petits traits sont ensuite repassés dans
  l'étape des hachures (décision de Grégory, 2026-12-10). Après « Les aplats : le corps », chaque élément a
  sa **finition**, « Repasser et noircir : <titre> » : son trait repassé, puis ses aplats, dans l'ordre de
  la séquence (REQ-148). Un élément sans trait ni aplat hors de ses hachures (une trame de points) n'a pas
  de finition. Les étapes « … : le reste de la case » disparaissent : elles réunissaient tous les éléments
  en une seule étape, trop chargée sur Itachi (11 éléments, V.md). Les étapes 00 à 07 (construction) ne
  portent que sur le personnage principal.
- **Parties d'un élément (REQ-147, 2026-12-10)** : un élément peut déclarer `parties`, une liste de
  `{"id", "titre", "polygones"}` avec `outil`, `texte` et `pourquoi` facultatifs, comme les parties du
  personnage. Ce sont alors les identifiants des parties qui entrent dans `sequence_croquis`, pas celui de
  l'élément ; une partie absente de la séquence, ou l'élément lui-même dans la séquence, fait refuser
  l'analyse. L'encre de l'élément va à ses parties par la règle des parties du personnage : la première
  partie dont la zone contient le pixel, sinon la plus proche. Un élément sans `parties` garde une seule
  étape de croquis. La finition reste une étape par élément. La consigne demande une partie par geste de
  quelques minutes (PRINCIPES.md 11) et une partie par ligne pour un texte.
- **Consigne par défaut (REQ-149, 2026-12-10)** : un élément ou une partie d'élément sans `outil` ni
  `texte` affiche ceux de son type. Un `outil` ou un `texte` déclaré remplace seulement le champ qu'il
  donne.

  | Type | Outil | Texte |
  |---|---|---|
  | `personnage` | HB, léger | `<ul><li>Le contour d'abord, d'un trait léger, puis les lignes intérieures.</li></ul>` |
  | `bulle` | HB, léger | `<ul><li>Trace le contour d'un seul geste souple, puis ferme-le.</li><li>La pointe va vers celui qui parle.</li></ul>` |
  | `texte` | HB, léger | `<ul><li>Trace deux lignes guides très légères pour chaque ligne de texte, à la hauteur des lettres.</li><li>Écris d'abord le squelette de chaque lettre, puis épaissis-la.</li></ul>` |
  | `onomatopee` | HB, léger | `<ul><li>Pose le squelette de chaque lettre d'un trait, puis dessine son épaisseur autour.</li></ul>` |
  | `decor` | HB, léger | `<ul><li>Les grandes lignes d'abord, les détails ensuite.</li></ul>` |
  | `trame` | HB, mine couchée | `<ul><li>Ne dessine pas les points un par un : ombre la zone d'un gris léger et régulier, mine couchée.</li><li>Garde une limite nette avec le blanc.</li></ul>` |
  | `effet` | HB puis B | `<ul><li>Chaque trait d'un seul geste rapide, du départ vers la pointe, en relâchant la pression.</li></ul>` |

- **Encre (REQ-145, 2026-12-10)** : un pixel est de l'encre s'il est plus sombre que 128, ou plus sombre
  de plus de 40 niveaux que le **fond local** : la case en niveaux de gris après une fermeture
  morphologique par un disque de 31 px (qui efface les traits sombres plus fins que lui), puis un flou
  gaussien d'écart type 15 px. Le seuil absolu garde les grands aplats, que la fermeture n'efface pas ;
  le seuil relatif prend les traits clairs, le texte gris et le papier gris d'une photo. Mesures du
  2026-12-10 : sur case-4 (photo, papier vers 190), un seuil fixe de 200 prendrait 81 % de la case, le
  seuil d'Otsu (138) ne change presque rien ; la règle retenue rend le texte, les lignes de vitesse et les
  hachures du nez. Sur l'exemple (dessin au crayon, CC BY 4.0), 128 ne gardait que 76 421 px sur
  309 909 : un trait sur quatre. Les analyses existantes couvrent déjà la nouvelle encre (0 px non
  dessiné sur l'exemple, Goku et case-4 ; 73 px sur Itachi, 3 sur case-3). Les trois nombres sont des
  constantes nommées de `couches.py`.
- **Rendu (REQ-146, 2026-12-10)** : sur la feuille et dans le zoom, un pixel dessiné prend la couleur de
  son étape (gris du croquis, noir, rouge de l'étape en cours) avec l'opacité
  α = (fond − gris) / (fond − noir), bornée à [0, 1], où « noir » est le gris le plus sombre de la case.
  Les masques ne changent pas : aucun pixel n'est ajouté (REQ-13). Un trait clair reste clair, et le bord
  d'un trait garde les gris intermédiaires du modèle, au lieu d'un escalier noir agrandi par le zoom.
- **Chevauchement (décision Q7)** : un pixel d'encre contenu dans plusieurs zones va d'abord au
  personnage principal, puis au premier élément de la liste `elements` qui le contient, comme la règle
  des parties du format actuel. Un texte se déclare donc avant sa bulle.
- **Zones grossières (décision Q8, Grégory, 2026-12-08)** : seuls des nombres, des chaînes et des listes
  de points ; une chaîne qui commence par `data:` ou un champ inconnu fait refuser l'analyse (REQ-64).
  **Aucune limite chiffrée** du nombre de points par polygone : depuis le repli de M1 (ADR-0014), le
  service livre l'encre, et la raison juridique de la limite est tombée ; le coût est borné par le
  plafond d'analyse (REQ-74). La consigne demande des zones grossières, pour le coût. M4.9 relève le
  nombre de points par polygone sur les quatre cases, et la mesure du coût (M5) dira s'il pèse.
  Référence : l'analyse d'Itachi a des polygones de parties de 4 à 19 points (médiane 7), et un contour du
  personnage de 112 et 89 points.
- **Textes HTML (REQ-144, 2026-12-10)** : une chaîne de l'analyse ne contient que les balises `p`, `ul`,
  `li` et `b`, sans attribut ; toute autre balise, ou un attribut, fait refuser l'analyse, avec ou sans
  `elements`. Le moteur lit chaque chaîne avec `html.parser` de la bibliothèque standard, qui décode les
  entités comme le navigateur : `&#100;ata:` ou ` DATA:` dans un attribut n'y échappent pas. Les textes
  viennent du modèle, qui lit la case de l'acheteur ; un texte dans l'image ne doit pas pouvoir faire
  entrer une image, un lien ou un script dans la page livrée.
- Avec `elements`, `a_omettre` ne retire plus d'encre du décompte de REQ-61 : toute l'encre du cadre
  compte. Le contrôle automatique échoue donc si une zone est omise (REQ-101).

### 4.8 Boucle d'analyse (M3, service)

Détail dans ADR-0011. Points fixés par le matériau (source : docs/cadrage/appetit-2/02-recherche.md, « Le
cache coupe 70 à 85 % », recommandation) :

- Modèle `claude-opus-5-5`, effort `low` ou `medium` (tranché par la mesure M3), sans cascade ; aucun
  champ de raisonnement dans la sortie (déclencheur connu de refus `reasoning_extraction`).
- La case part en base64 dans le premier message (REQ-70) ; l'historique ne fait que s'allonger par la
  fin, sous cache ; les recadrages sont petits et ciblés.
- Les outils sont ceux du moteur (`mesurer`, `couches`, `grille`, `verifier`, `construire`) et le
  prétraitement, exposés comme outils client à schéma strict.
- **Plafond d'analyse** (REQ-74) : un budget de tâche (minimum 20 000 tokens, fonction bêta) plus un
  nombre de tours et un coût cumulé maximaux, calculés à chaque tour depuis `usage` ; valeurs : question Q4.
- **Délai d'analyse** (REQ-76) : valeur : question Q4.
- **Refus** (REQ-75) : `stop_reason: "refusal"` arrête tout ; le paramètre de repli serveur (`fallbacks`)
  n'est pas envoyé (question Q3).
- **Journal** : une ligne JSON par tour (numéro, `usage` complet, `stop_reason`, durée), sans la case ni
  aucune image ; c'est ce que lit le script de coût (REQ-71 à REQ-73).

### 4.9 Commande

États : `en_attente_paiement` → `en_analyse` → (`en_relecture`) → `livree` ; tout état non final peut
mener à `remboursee` (avec une raison : `refus`, `plafond`, `delai`, `controle`, `relecture`, `24h`), et
`en_attente_paiement` à `abandonnee` (REQ-92) (proposed).

Champs : `numero` (C-1, C-2…), `jeton` (lien), `email`, `analyse` (JSON), dates de
paiement, de livraison, de suppression des images d'étape et de suppression de l'analyse, `raison`, identifiants Stripe, texte et heure des attestations
et du renoncement (preuve de l'accord exprès). La case n'est **pas** un champ : elle vit en mémoire ou
sur un disque temporaire en RAM, jamais dans la base (§1.2).

### 4.10 Empreinte perceptive (retirée le 2026-12-08, repli de M1)

Plus rien ne compare une case redonnée (ADR-0014) ; texte gardé pour mémoire. Proposé (source : docs/cadrage/appetit-2/03-pitch.md §3 point 3, « empreinte perceptive (tolérante à une
recompression) » ; forme : (proposed)) : la case est ramenée aux dimensions analysées, convertie en gris,
réduite à 32 × 32, puis une DCT (SciPy) donne un hachage de 64 bits (pHash). Deux cases concordent si
leur distance de Hamming est au plus le seuil d'empreinte (question Q6, à mesurer sur des
recompressions JPEG et des captures par messagerie).

### 4.11 Lien de la commande

- Lien : `https://<domaine>/c/<jeton>`, jeton de 128 bits tirés au hasard (`secrets.token_urlsafe(16)`)
  (proposed). La page livrée demande au service l'état de la commande et, une fois livrée, les textes et
  les images d'étape (§4.13).
- La case part vers le service au moment de payer, avant la redirection vers Stripe, pour qu'un onglet
  fermé au retour du paiement ne bloque pas l'analyse ; sans paiement, elle est supprimée à l'expiration de
  la session (REQ-92) (proposed, question Q2).

### 4.12 Paiement et e-mails

Détail dans ADR-0012 et ADR-0013 (proposed) :

- Une session Stripe Checkout par commande, 9,99 € (REQ-90), `client_reference_id` = numéro de commande,
  `consent_collection.terms_of_service = required` pour les CGV (REQ-89) ; expiration courte, à revérifier
  (minimum de Stripe).
- Attestations et renoncement recueillis sur notre page avant la création de la session (REQ-84 à
  REQ-88), parce que les champs personnalisés de Checkout ne proposent pas de case à cocher (à revérifier).
- Événements `checkout.session.completed` (REQ-91) et `checkout.session.expired` (REQ-92), signature
  vérifiée ; remboursements par l'API Refunds (REQ-103 à REQ-105, REQ-109). Les frais Stripe ne sont pas
  rendus (source : docs/cadrage/appetit-2/02-recherche.md, dernière section).
- E-mails : confirmation (REQ-120, REQ-121), prêt (REQ-122), remboursement (REQ-123), commande à relire
  (REQ-107), accusé de rétractation (REQ-133). Texte exact dans `design.md` (à étendre).

### 4.13 Images d'étape (ADR-0014, 2026-12-08)

- Au contrôle (REQ-101, REQ-102), le service appelle `composer_pas_a_pas(case, analyse)` une fois : le
  décompte de l'encre non dessinée décide du contrôle, les images sont écrites en JPEG de qualité 82
  dans `<dossier des images>/<jeton>/etape-NN.jpg` (REQ-137), puis la case est supprimée (REQ-110).
- Elles sont servies sous `/c/<jeton>/etapes/NN.jpg`, et seulement là (REQ-139), avec
  `Cache-Control: private, no-store` (proposed).
- Une tâche périodique, comme celle de REQ-105, supprime le dossier 30 jours après la livraison
  (REQ-140) ; le remboursement le supprime aussi (REQ-141). Le dossier est exclu des sauvegardes.
- Mémoire : 1,4 Go au plus pour une case de 4 000 px (mesure du 2026-12-08) ; instance DEV1-S, sans
  fichier d'échange (§1.2, la case n'est jamais sur disque).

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

### 5.1 Appétit 2 (proposé le 2026-12-02)

- **Identité Pyodide** (CA-50, retirée le 2026-12-08) : les tests de `tests/navigateur` restent, comme
  trace de M3.9 et M3.10 ; aucune nouvelle ligne n'y ajoute de test.
- **Images d'étape** (CA-137) : le test du service compare chaque image gardée, après décodage du JPEG,
  à celle que `construire.py` écrit pour la même case (même qualité 82), octet par octet.
- **Bords simulés** : Stripe, le modèle, le service d'e-mail et l'horloge sont des adaptateurs remplacés
  dans les tests par des doubles (des faux de services tiers, pas de notre code). Aucun test n'appelle
  l'API d'Anthropic ni Stripe pour de vrai ; les analyses réelles sont des actions de Grégory (M3,
  recette), hors de `commands.check`.
- **Webhooks** : charges utiles d'exemple de la documentation Stripe, signées dans le test avec un secret
  de test.
- **Temps** : horloge injectée pour REQ-105, REQ-126 (CA-105, CA-126).
- **Mesures hors CI** : REQ-52 (téléphone de référence, mesurée en M3.11) et M2 sur Itachi et Goku se mesurent à la main,
  sur le poste de Grégory, avec leurs résultats dans la note de progrès ; les cases protégées n'entrent
  pas dans le dépôt.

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

### 6.1 Appétit 2 (proposé le 2026-12-02)

Actions humaines (comptes, secrets, publication, paiements réels) ; l'agent prépare, Grégory exécute
(source : AGENTS.md « Boundaries ») :

- **Démarches, semaine 1** : déclaration de la micro-entreprise (BIC, prestation de services), compte
  Stripe en mode test ; **dès le SIRET** : médiateur (≤ 50 € sur 3 ans), Stripe en mode réel (source :
  docs/cadrage/appetit-2/03-pitch.md §3 calendrier ; §4 piège 1).
- **Comptes** : clé d'API Anthropic avec une limite de dépense, instance, nom de domaine, service
  d'e-mail ; secrets dans un fichier d'environnement de l'instance, jamais dans le dépôt.
- **Déployer** : action de Grégory ; recette en semaine 7 (3 analyses réelles, une commande payée par un
  proche) (source : même document, §3 calendrier).
- **Purge** : une tâche quotidienne du service applique REQ-126 et REQ-127.
- **Pièces comptables** : le livre des recettes et les justificatifs de paiement (Stripe) sont gardés
  dix ans (C. com. L123-22 ; sources de la question Q1), hors
  de la base du service ; la base ne garde pas l'e-mail au-delà de REQ-127 (proposed, question Q1).
- **Refus en production** : chaque refus est remboursé et compté ; au-delà de 1 refus sur 10 commandes,
  Grégory décide (source : même document, §4 piège 3).
- **Adresse de retrait** : réponse sous 48 h, tâche de Grégory (source : docs/cadrage/appetit-2/02-recherche.md, conformité).
- **Registre CNIL et politique de confidentialité** : rédigés par Grégory sur modèles, avec les durées de
  REQ-110, REQ-111, REQ-126 (source : même document).

## 7. Délibérément absent

### 7.1 Appétit 2 (proposé le 2026-12-02)

| Absent | Condition qui le ferait revenir |
|---|---|
| Encre de la case livrée par le service (page ou PDF fait sur le service) | La porte M1 échoue (repli décidé d'avance) (source : docs/cadrage/appetit-2/03-pitch.md §5 no-go 1) |
| Ouverture sans la fidélité entière | — (no-go 2) |
| Prix modulé, abonnement, packs, prix libre, case gratuite | Des acheteurs qui reviennent (packs) (no-go 3) |
| Kit dans l'IA de l'acheteur, appli native, Etsy, Gumroad, Fiverr | Une demande explicite ; la fin de la règle Etsy (no-go 4) |
| Avocat, RC Pro avec option PI | Des revenus réels, ou une mise en demeure (no-go 5) |
| Nom de série ou case protégée dans la page, le référencement, les messages | Une licence (no-go 6) |
| Batch API, Files API pour l'analyse | — (no-go 7) |
| Ventes aux mineurs, couleur, vidéo | Une demande explicite des acheteurs (no-go 8) |
| Diffusion C2 de la fausse porte | — (no-go 9) |
| Cascade de modèles, Sonnet ou Haiku pour l'analyse, fast mode | Une mesure qui montre la qualité tenue à moindre coût (source : docs/cadrage/appetit-2/02-recherche.md, leviers écartés) |
| Réutilisation d'une analyse par empreinte | Un volume de commandes et une réponse sur H23 (même source) |
| Marchand de référence (Stripe Managed Payments, Creem) | Plus de 10 000 € HT de ventes vers d'autres pays de l'UE (même source, conformité) |
| Interface d'administration web | La relecture locale ne suffit plus (source : conversation 2026-12-02) |
| Traits crayonnés pâles comptés comme encre ; report en pleine page A4 | Une décision de Grégory (source : docs/cadrage/appetit-2/01-probleme.md, « non retenus à ce stade ») |
| Profil TypeScript | Inchangé : seulement si un moteur JavaScript remplace Pyodide (ADR-0003, ADR-0009) |

### 7.2 Appétit 1 (historique)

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
