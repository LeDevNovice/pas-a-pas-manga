# Coût par analyse d'une case de manga sur l'API Anthropic : leviers et risque de refus

Notes relevées le 2 décembre 2026. Sources : la documentation officielle platform.claude.com (pages lues ce jour-là) et les conditions juridiques d'anthropic.com. Les passages marqués **[Avis]** sont des opinions ou des estimations du chercheur, pas des faits sourcés.

Conventions de calcul : les prix sont en dollars US par million de tokens (MTok). « Opus 5.5 » désigne `claude-opus-5-5`, et de même pour les autres modèles.

## 1. Prix actuels (fin 2026) des quatre modèles visés

### Takeaway
La page officielle confirme les quatre modèles et leurs prix. En $/MTok entrée/sortie : Opus 5.5 4/20, Sonnet 5.5 2/10, Haiku 5.5 0,10/0,50 (au-delà de 100 000 tokens de prompt : 0,50/2,50), Fable 5.2 8/40. Le Batch API retire 50 % de chaque token. La lecture de cache coûte 0,05× l'entrée sur Opus et Sonnet 5.5, 0,1× sur Haiku 5.5 et 0,025× sur Fable 5.2. Une image coûte ⌈l/28⌉×⌈h/28⌉ tokens, plafonnée à 4 784 tokens et 2 576 px de grand côté.

### Cited Findings
- Tarifs par MTok. Colonnes : entrée de base / écriture cache 5 min / écriture cache 1 h / lecture cache / sortie. [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  - Fable 5.2 : 8 / 10 / 16 / 0,20 / 40.
  - Opus 5.5 : 4 / 5 / 8 / 0,20 / 20.
  - Sonnet 5.5 : 2 / 2,50 / 4 / 0,10 / 10.
  - Haiku 5.5 avec un prompt ≤ 100 000 tokens : 0,10 / 0,125 / 0,20 / 0,01 / 0,50.
  - Haiku 5.5 avec un prompt > 100 000 tokens : 0,50 / 0,625 / 1 / 0,05 / 2,50.
- Multiplicateur de lecture de cache : 0,05× l'entrée sur Opus 5.5 et Sonnet 5.5, 0,025× sur Fable 5.2, 0,1× sur les autres modèles (dont Haiku 5.5). Écriture : 1,25× pour le cache de 5 min, 2× pour celui de 1 h. — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Prix en Batch, entrée/sortie par MTok : Fable 5.2 4/20, Opus 5.5 2/10, Sonnet 5.5 1/5, Haiku 5.5 0,05/0,25 (0,25/1,25 au-delà de 100 000 tokens). La remise de 50 % s'ajoute à celle du cache : « Batch API and prompt caching discounts can be combined ». — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Contexte long : Opus, Sonnet et Fable facturent tout le contexte de 1 M de tokens au tarif standard (« A 900k-token request is billed at the same per-token rate as a 9k-token request »). Exception : Haiku 5.5. Pour lui, un prompt de plus de 100 000 tokens, lectures et écritures de cache comprises, paie le tarif majoré. — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- `inference_geo: "us"` multiplie tous les prix par 1,1. Le routage mondial, par défaut, reste au prix standard. — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Le fast mode coûte 2× le prix standard (Opus 5.5 : 8/40 ; Fable 5.2 : 16/80) et n'est pas compatible avec le Batch. — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Outils : leur présence ajoute un prompt système de 286 tokens sur Opus, Sonnet et Haiku 5.5, plus les définitions d'outils, les blocs `tool_use` et les blocs `tool_result`. — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Le nouveau tokenizer (modèles 4.7 et suivants) produit environ 30 % de tokens de plus pour un même texte. — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Formule image : « Each patch is a 28×28-pixel block… An image, therefore, costs ⌈width / 28⌉ × ⌈height / 28⌉ visual tokens ». — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Les modèles 4.7 et suivants, donc les quatre modèles visés, sont au palier haute résolution : 2 576 px de grand côté et 4 784 tokens visuels au maximum. Au-delà, l'image est réduite. Les autres modèles plafonnent à 1 568 px et 1 568 tokens. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Exemples de coût image sur le palier haute résolution : 1 000×1 000 px → 1 296 tokens ; 1 920×1 080 → 2 691 ; 2 000×1 500 → 3 888 ; 3 840×2 160 → réduite à 2 576×1 449 → 4 784 tokens. La documentation chiffre l'image de 1 MP à environ 5,18 $ les mille sur Opus 5.5. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Limites d'image : 8 000×8 000 px au maximum ; 10 Mo en base64 par image sur l'API ; jusqu'à 600 images par requête. Au-delà de 20 images dans une requête, une limite de dimension plus stricte s'applique (la doc conseille ≤ 3 000 px). Requête de 128 Mo au maximum. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Effort (`output_config.effort` : low, medium, high, xhigh, max) :
  - Opus 5.5 : le thinking ne peut pas être désactivé. `{type:"disabled"}` renvoie une erreur 400, et l'effort par défaut est `medium`.
  - Sonnet 5.5 : effort par défaut `high` ; le mode `thinking: {type:"between_tools"}` coupe le thinking.
  - Haiku 5.5 : effort par défaut `medium`.
  - Fable 5.2 : thinking toujours actif.
  - Source : documentation de référence du skill claude-api, qui reprend [Migrating to Claude Opus 5.5](https://platform.claude.com/docs/en/about-claude/models/migration-guide).
- Mesures d'Anthropic, Opus 5.5 sur SWE-bench Pro, coût par tâche selon l'effort : low 87,4 % de réussite pour 0,11 $ ; medium 92,8 % pour 0,21 $ ; high 95,3 % pour 0,29 $ ; xhigh 96,7 % pour 0,74 $. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Le « task budget » (bêta `task-budgets-2026-03-13`) fixe à la boucle agentique un plafond de tokens que le modèle connaît, avec un minimum de 20 000. Disponible sur Opus, Sonnet et Haiku 5.5 et sur Fable 5.2. — documentation de référence du skill claude-api ([Optimizing for cost](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence))

### Inferences
- **[Avis]** La mesure actuelle ne colle pas avec ces prix. 317 000 tokens Opus pour environ 9 $ font en moyenne 28 $/MTok, plus cher que la sortie d'Opus 5.5 (20 $/MTok). Le chiffre de 317 000 tokens ne compte donc sans doute qu'une partie des tokens, par exemple sans les lectures de cache, ou bien la session tournait sur un Opus plus ancien (Opus 5 : 5/25 $). Il faut relever `usage` tour par tour (input, cache_creation, cache_read, output) avant de chiffrer quoi que ce soit.
- **[Avis]** Une image de case haute résolution coûte au plus 4 784 tokens, soit environ 0,019 $ en entrée sur Opus 5.5 et 0,001 $ en lecture de cache. L'image en elle-même ne pèse rien. Ce qui coûte, c'est de la relire à chaque tour sans cache, et la sortie (thinking compris).

### Gaps
- La page de prix ne donne pas le détail des tokens de thinking. Ils sont facturés comme des tokens de sortie, mais les volumes par niveau d'effort pour une tâche de vision ne sont pas publiés.
- Rien n'explique le 9 $ pour 317 000 tokens avec les prix d'Opus 5.5. Il faut le détail de la session.

## 2. Le cache de prompt dans une boucle agentique multi-tours

### Takeaway
C'est le premier levier, et il ne coûte rien en qualité. Le préfixe (outils, système, image, historique) se relit à 0,05× l'entrée sur Opus et Sonnet 5.5. Anthropic mesure qu'une boucle sans cache coûte 3,1 à 7,3 fois plus cher. Deux durées existent : 5 min (écriture à 1,25×) et 1 h (écriture à 2×). Le minimum cacheable est de 512 tokens sur les modèles 5.5.

### Cited Findings
- Peuvent être mis en cache : les outils, le système, les messages texte, les images et documents des tours utilisateur, les blocs `tool_use` et `tool_result`. Les blocs de thinking des tours précédents sont mis en cache avec le reste. — [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- « Cache hits require 100 percent identical prompt segments, including all text and images ». Ce qui invalide le cache, dans l'ordre outils → système → messages : changer les définitions d'outils invalide tout ; ajouter ou retirer une image invalide les messages ; changer `tool_choice`, les paramètres de thinking ou l'effort de premier niveau invalide aussi les messages. — [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- « Cache remains valid when only tool results are provided as user messages ». Sur les modèles récents, dont Haiku 5.5 et toute la gamme 5.x, les blocs de thinking sont conservés même quand on ajoute un contenu utilisateur. — [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- Durée de vie : 5 min par défaut, rafraîchie gratuitement à chaque lecture ; 1 h en option (`"ttl": "1h"`). Une requête accepte au plus 4 points d'arrêt de cache. Le mode automatique (un `cache_control` au niveau racine) déplace le point d'arrêt à mesure que la conversation grandit. — [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- Le cache est cloisonné par organisation, et aussi par workspace sur l'API Claude. — [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- Mesures d'Anthropic (coût sans cache rapporté au coût avec cache) : SWE-bench Pro, Opus 5.5 : 3,3× ; Sonnet 5.5 : 3,1× ; agent de tri sur Sonnet 5.5 : 7,3×. Sur une journée de trafic réel, les boucles d'agents lisent en médiane 84 % de leur entrée depuis le cache. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Seuil de rentabilité du cache d'1 h : « about 1 turn in 30 on Claude Sonnet 5.5 and Claude Opus 5.5 ». « At 1 turn in 10 the 5-minute setting cost 54% more ». — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Messages système en cours de conversation (`role: "system"` dans `messages`) et effort réglé message par message (bêta) : ils changent la consigne sans invalider le préfixe en cache. Disponibles sur Opus, Sonnet et Haiku 5.5. — documentation de référence du skill claude-api ([Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))
- Les caches sont propres à chaque modèle. Une cascade de modèles perd donc la réutilisation du cache d'un modèle à l'autre. — documentation de référence du skill claude-api ([Optimizing for cost](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence))

### Inferences
- **[Avis]** Modèle illustratif, calculé par le chercheur. Hypothèses : préfixe de 12 800 tokens (8 000 de système et outils, 4 800 d'image) ; chaque tour ajoute 1 500 tokens de sortie et 2 000 tokens de résultat d'outil (un crop d'environ 1 500 tokens visuels et du texte) ; écriture en cache de 5 min. Coût de la boucle, sans cache → avec cache :

  | Modèle | 15 tours | 30 tours | 60 tours |
  | --- | --- | --- | --- |
  | Opus 5.5 | 2,69 $ → 0,86 $ | 8,53 $ → 1,83 $ | 29,65 $ → 4,25 $ |
  | Sonnet 5.5 | 1,34 $ → 0,43 $ | 4,26 $ → 0,91 $ | 14,83 $ → 2,12 $ |
  | Haiku 5.5 | — | 0,21 $ → 0,05 $ | — |

  Le chiffre Haiku 5.5 sous-estime un peu le coût, car le contexte dépasse 100 000 tokens vers le 28e tour. Les 30 tours sans cache sur Opus (8,5 $) tombent sur l'ordre de grandeur du cas chargé mesuré (environ 9 $). Économie attendue du cache : 70 à 85 %.
- **[Avis]** Une fois le cache en place, la sortie (thinking compris) devient le premier poste : 30 tours × 1 500 tokens × 20 $/MTok font 0,90 $ sur 1,83 $. Les leviers suivants sont donc l'effort, des sorties plus courtes et moins de tours.
- **[Avis]** Pour garder le cache, l'historique doit être strictement ajouté en fin, sans jamais réécrire un ancien tour. Les crops et overlays vont dans des `tool_result` ajoutés en fin, et l'image de la case n'est envoyée qu'une fois, en tête de conversation. Le Files API (`file_id`) ou le base64 sont stables. Une URL dont les octets changent casse le cache.

### Gaps
- Anthropic ne publie aucune mesure de taux de cache sur une boucle de vision chargée en images. Les chiffres publiés portent sur le code et la recherche.

## 3. Batch API (−50 %) : compatible avec une boucle agentique ?

### Takeaway
Le Batch API traite des requêtes isolées : chaque appel d'une boucle devrait attendre son lot, jusqu'à 24 h, généralement moins d'1 h. Il ne convient pas à une analyse interactive en plusieurs tours. Il reste utile pour des étapes en un seul appel et sans attente : pré-analyse, vérification, légendes, recalculs nocturnes. La remise s'ajoute à celle du cache, mais un cache de 5 min a peu de chances de survivre entre deux lots.

### Cited Findings
- « most batches finishing in less than 1 hour ». Les résultats sont disponibles quand tout le lot est terminé, ou au bout de 24 h. Ce qui n'est pas traité en 24 h expire et n'est pas facturé. Un lot compte au plus 100 000 requêtes ou 256 Mo. — [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
- Le Batch accepte la vision, les outils, les conversations multi-tours (une requête porte un historique complet) et le cache. Il n'accepte pas le paramètre `fallbacks`. La doc recommande le cache d'1 h, puisque les lots durent souvent plus de 5 min. — [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
- Le Batch n'est pas éligible à la Zero Data Retention : les données sont conservées 29 jours. — [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
- « The Batch API takes 50% off every token of a request, including cached ones, in exchange for results arriving any time within 24 hours ». — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)

### Inferences
- **[Avis]** Une boucle de N tours en Batch prendrait N fois le délai d'un lot, soit plusieurs heures pour 20 à 30 tours. C'est incompatible avec un utilisateur qui attend sa case.
- **[Avis]** Deux usages compatibles :
  - une architecture « en passes » où chaque étape tient en un appel (par exemple une passe de mesures sur des crops précalculés en Python, puis une passe d'écriture du JSON), si le produit accepte un rendu différé (« votre pas-à-pas arrive par e-mail ») ;
  - les tâches internes : évaluations, régression de qualité sur un corpus de cases.
- **[Avis]** Gain réel attendu : −50 % sur la seule part passée en Batch. Avec un cache d'1 h écrit à 2×, il faut au moins deux lectures dans l'heure pour être gagnant.

### Gaps
- Aucune donnée publiée sur la latence réelle des lots, en dehors de « most < 1 h ».

## 4. Routage : quelles sous-tâches confier à un modèle moins cher ? Précision vision Opus/Sonnet/Haiku

### Takeaway
Selon Anthropic, avant de bâtir une cascade de modèles, il faut d'abord essayer un seul modèle fort avec un effort plus bas : souvent aussi bien, et un seul cache. Sur un tableau de bord tiers (Roboflow), Opus 5.5 garde un petit avantage en vision sur Sonnet 5.5 (85,5 % contre 83,8 % en moyenne ; 83,0 % contre 76,4 % en raisonnement) pour environ la moitié du coût par échantillon côté Sonnet. Aucune source officielle ne compare les modèles sur la mesure spatiale.

### Cited Findings
- Coût par tâche résolue (SWE-bench Pro, mesures Anthropic) : Sonnet 5.5 high 87,6 % pour 0,11 $ ; Opus 5.5 low 87,4 % pour 0,12 $ ; Opus 5.5 medium 92,8 % pour 0,22 $. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Politique « effort low, puis relance en high en cas d'échec » sur Opus 5.5 : environ 97 % de réussite pour environ 0,17 $ la tâche, contre 95,3 % pour 0,29 $ « tout en high ». Il faut pour cela un signal d'échec fiable. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Délégation : Opus 5.5 avec des sous-agents Sonnet 5.5 « matches Opus 5.5 alone, at medium, for about a third less ». Des sous-agents Haiku 5.5 réduisent le coût de 32 % mais font perdre environ 4 points de réussite. La délégation aide sur un travail plus grand qu'une fenêtre de contexte ; pour une chaîne dépendante qui tient dans un contexte, un seul modèle à effort plus bas est meilleur. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- L'outil « advisor », un exécutant moins cher conseillé par un modèle plus fort : +1,7 point, dans le bruit, pour 2,1 fois le coût en codage. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Opus 5.5 lit graphiques, diagrammes et captures avec plus de précision à tous les niveaux d'effort. Même en effort low, il lit mieux les graphiques qu'Opus 5 à son effort maximal, avec environ un dixième des tokens de sortie. Il est plus fiable sur le sens qui dépend de la position (quelles boîtes une flèche relie). — documentation de référence du skill claude-api ([Migrating to Claude Opus 5.5](https://platform.claude.com/docs/en/about-claude/models/migration-guide))
- Sur les entrées les plus denses, deux choses ajoutent encore de la précision : une résolution plus haute, et des outils (crop, zoom, mesure avec PIL ou OpenCV). « It uses these tools more effectively at higher effort levels ». — même source
- Sonnet 5.5 : avec des outils de crop et de zoom en effort high, il lit les graphiques mieux que sans outil en effort max, « at a fraction of the cost ». Sur les dessins techniques, les outils n'aident qu'à partir de high. — documentation de référence du skill claude-api ([Migrating to Claude Sonnet 5.5](https://platform.claude.com/docs/en/about-claude/models/migration-guide))
- Limite officielle : « Claude's coordinate and localization outputs are approximate… verify outputs before relying on them ». Le comptage est approximatif. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Roboflow Vision Evals (tiers, pages de comparaison générées) : Opus 5.5 à 85,5 % de moyenne (3e sur 57), Sonnet 5.5 à 83,8 % (7e sur 60). Écart en raisonnement : 83,0 % contre 76,4 %. Coût moyen par échantillon : 0,0065 $ pour Sonnet contre 0,014 $ pour Opus. Sonnet 5.5 obtient 74,3 % en détection d'objets et 79,3 % en comptage. — [Roboflow, Opus 5.5 vs Sonnet 5.5](https://playground.roboflow.com/models/compare/claude-opus-5-5-vs-claude-sonnet-5-5) ; une autre page de Roboflow donne 85,9 % pour Opus 5.5 en raisonnement en effort high : les chiffres dépendent de l'effort ([Roboflow, Opus 5.5](https://playground.roboflow.com/models/anthropic/claude-opus-5-5))
- SpatialScout (localisation 3D, résumé tiers) : Opus 5.5 est le meilleur VLM testé, avec 41,71 % de recouvrement moyen, mais seulement 3,25 % des objets placés au seuil strict. Sonnet 5.5 n'a pas été testé. — [AI Weekly alert](https://aiweekly.co/alerts/claude-opus-55-precisely-maps-325-of-spatialscout-objects). Source secondaire (une simple alerte), non vérifiée sur le papier original.

### Inferences
- **[Avis]** Découpage plausible des sous-tâches :
  - Mesurer (distances, angles, proportions) : à confier au code Python, jamais au modèle, puisque la doc déclare les coordonnées « approximate ».
  - Choisir les crops, comprendre la pose, les masses et les volumes : c'est là qu'Opus garde l'avantage. Garder Opus 5.5, en effort low ou medium.
  - Rédiger les légendes des étapes : texte seul, à partir du JSON. Sonnet 5.5 en effort low ou Haiku 5.5 suffit ; ce texte peut passer en Batch s'il est différé.
  - Vérifier le JSON contre le rendu : modèle moins cher, ou contrôles déterministes.
- **[Avis]** Première mesure à faire, puisque Anthropic dit qu'un modèle à effort bas bat souvent une cascade : la même boucle sur Opus 5.5 en effort low, puis Sonnet 5.5 en effort medium, comparées sur un jeu de cases notées.
- **[Avis]** Le refus observé sur Sonnet (section 8) pèse dans le routage : si Sonnet refuse sur certaines cases, un routage vers Sonnet ajoute des échecs et des relances.

### Gaps
- Aucun benchmark officiel ou tiers solide sur la mesure spatiale fine (proportions, angles de membres, points d'appui) sur des dessins au trait ou en noir et blanc. Seule une évaluation sur cases annotées par le projet tranchera.
- Aucun chiffre public de Fable 5.2 en vision. À 8/40 $, deux fois Opus 5.5, il n'a pas de raison d'être dans un produit à 4,5 $ par case.

## 5. Réduction d'échelle et tuilage des images : tokens contre précision

### Takeaway
Une case pleine résolution coûte au plus 4 784 tokens, environ 0,019 $ sur Opus 5.5 hors cache. Réduire l'image économise peu, et la doc dit que la haute résolution aide sur les entrées denses. Le gain se joue plutôt sur le nombre d'images renvoyées dans la boucle : des crops ciblés et petits plutôt que des captures pleine taille répétées.

### Cited Findings
- La haute résolution consomme jusqu'à environ trois fois plus de tokens que le palier standard. La doc conseille : « If you don't need the additional fidelity… downsample images before sending ». — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Il faut redimensionner soi-même avant l'envoi pour simplifier les flux à coordonnées. Le modèle renvoie des coordonnées en pixels de l'image après redimensionnement. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Une image de moins de 200 px ou de mauvaise qualité augmente le risque d'erreur. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Pour les entrées denses, Opus 5.5 gagne en précision avec des images en plus haute résolution, surtout pour les dessins techniques, et avec des outils de crop. — documentation de référence du skill claude-api ([Migrating to Claude Opus 5.5](https://platform.claude.com/docs/en/about-claude/models/migration-guide))
- Au-delà de 20 images dans une requête, une limite de dimension plus stricte s'applique. Les images des anciens tours et celles nichées dans des `tool_result` comptent. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)

### Inferences
- **[Avis]** Ordres de grandeur sur Opus 5.5 :
  - une case de 2 576 px coûte environ 4 784 tokens ; un crop de 512×512 px, environ 361 tokens ;
  - 20 crops de 512 px ajoutent environ 7 200 tokens au contexte, que chaque tour relit (à 0,05× s'ils sont en cache) ;
  - 20 overlays pleine case ajoutent environ 96 000 tokens.

  Économie attendue : l'essentiel du poids « image » de la boucle, avec un risque qualité faible si les crops sont choisis par le modèle ou par la segmentation.
- **[Avis]** Le tuilage systématique de la case, à l'inverse, risque de faire perdre le contexte global (la pose entière). Mieux vaut une vue globale unique en haute résolution, puis des crops à la demande. La boucle doit aussi rester sous 20 images par requête, ou sous 3 000 px par image.

### Gaps
- Aucune mesure publiée sur la précision en fonction de la résolution pour du dessin au trait. À tester : case entière à 2 576 px contre 1 568 px sur le jeu d'évaluation.

## 6. Réduire le nombre de tours : prétraitement Python déterministe

### Takeaway
Pas de source officielle qui chiffre ce levier pour la vision. Mais la doc d'Anthropic va dans le même sens : donner des outils (crop, mesure, code) est plus rentable que d'augmenter le thinking, et un travail fait dans du code coûte bien moins que des données recopiées dans le prompt (un douzième dans leur exemple). Précalculer en Python les composantes, les bulles et les silhouettes, et les fournir dès le premier tour, devrait retirer de nombreux tours de mesure.

### Cited Findings
- « on this model tool use is a markedly more cost-effective lever than raising thinking alone » (vision, Opus 5). — documentation de référence du skill claude-api ([Migrating to Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/migration-guide))
- Fichiers de données traités par l'exécution de code plutôt que collés dans le prompt : 25 réponses justes sur 25 pour 0,40 $, contre 7 sur 25 pour 5,01 $ (« about a twelfth as much »). — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Alléger les entrées a retiré encore 21 à 26 % de la facture d'un petit agent de tri. Des réponses plus courtes (format en une ligne contre une note en six sections) font passer la facture de 1,40 $ à 0,49 $ à précision égale. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Un effort plus bas donne « fewer and more-consolidated tool calls ». En effort low, en revanche, le modèle peut répondre sur une impression d'ensemble sans appeler l'outil de crop. Il faut vérifier les appels dans les journaux. — documentation de référence du skill claude-api ([Migrating to Claude Fable 5.1](https://platform.claude.com/docs/en/about-claude/models/migration-guide))
- Les appels d'outils en parallèle (plusieurs `tool_use` dans un tour, tous les résultats renvoyés dans un seul message) réduisent le nombre d'allers-retours. — documentation de référence du skill claude-api ([Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview))
- Sorties structurées (`output_config.format`) ou `strict: true` sur les outils : un JSON valide dès le premier essai, sans tour de correction. Le forçage d'outil (`tool_choice` any/tool) renvoie une erreur 400 sur Opus et Sonnet 5.5. — documentation de référence du skill claude-api ([Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs))

### Inferences
- **[Avis]** Pipeline possible :
  1. OpenCV ou scikit-image : binarisation, composantes connexes, contours des bulles (ellipses blanches fermées), masque du texte (OCR, ou détection de zones de texte), séparation du fond et des personnages par densité de trait.
  2. Le résultat, en JSON compact (boîtes, aires, centroïdes, axes principaux), plus une planche d'overlays numérotés, est donné au modèle dès le premier tour.
  3. Le modèle choisit et nomme ; Python mesure sur demande, avec des appels groupés en parallèle.

  Économie attendue : diviser par 2 à 3 le nombre de tours (estimation non mesurée). D'après le modèle de la section 2, passer de 30 à 15 tours fait passer Opus de 1,83 $ à 0,86 $ avec cache.
- **[Avis]** Risque qualité : une segmentation classique se trompe sur les traits ouverts, les trames et les personnages qui se chevauchent. Le modèle doit pouvoir la contester, et le prétraitement doit rester une aide, pas une vérité.
- **[Avis]** Le JSON de l'analyse ne doit pas contenir de champ `reasoning` ou `thinking` : la doc cite ce cas comme déclencheur de refus `reasoning_extraction` (voir section 8).

### Gaps
- Je n'ai trouvé aucune source chiffrée sur la détection de bulles ou la segmentation de personnages de manga en CV classique (jeux de données type Manga109 non consultés dans cette session).

## 7. Réutiliser l'analyse d'une même case (hash perceptuel)

### Takeaway
Aucune fonction d'Anthropic ne réutilise une analyse entre requêtes : le cache de prompt exige des octets identiques, dure 1 h au plus et est cloisonné par workspace. Le levier relève donc de l'application : une empreinte perceptuelle de la case (pHash ou dHash) renvoie vers une analyse déjà payée. Une case retrouvée coûte alors environ 0 $ d'API.

### Cited Findings
- « Cache hits require 100 percent identical prompt segments, including all text and images ». Durée de vie maximale : 1 h. Pas de partage entre organisations, ni entre workspaces sur l'API Claude. — [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- L'API ne lit aucune métadonnée d'image. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)

### Inferences
- **[Avis]** Effet sur le coût : coût moyen = (1 − taux de reprise) × coût d'une analyse. Les cases célèbres (couvertures, scènes cultes) devraient se concentrer, mais le taux de reprise est inconnu avant le lancement. À mesurer : part des envois dont la distance de Hamming de pHash est sous un seuil, sur les premières semaines.
- **[Avis]** Un recadrage différent de la même case change le hash. Une réutilisation partielle (même personnage, même page) demande un appariement de caractéristiques (ORB ou SIFT) et pose la question de la fidélité. À limiter à l'identité quasi exacte.
- **[Avis]** Garder les analyses d'images d'utilisateurs pose une question de droits et de données personnelles (couverte par d'autres chercheurs).

### Gaps
- Aucune donnée sur la répétition des cases soumises par des utilisateurs de ce type de service.

## 8. Refus : politique d'usage, différences entre modèles, conduite à tenir

### Takeaway
Les quatre modèles visés ont des classifieurs de sécurité qui renvoient `stop_reason: "refusal"` (HTTP 200) avec une catégorie : cyber, bio, frontier_llm, reasoning_extraction ou general_harms. Le droit d'auteur n'est pas une catégorie nommée ; il tomberait au mieux dans `general_harms` ou dans un refus du modèle lui-même. Les CGU commerciales font porter au client la garantie d'avoir les droits sur les entrées. Le refus de Sonnet, observé une seule fois dans Claude Code, ne prouve pas de différence entre modèles : il faut le reproduire sur l'API, avec plusieurs essais. Conduite : traiter le refus comme un résultat produit (message à l'utilisateur, pas de facturation), éventuellement un repli serveur vers le modèle recommandé, et jamais de reformulation destinée à contourner.

### Cited Findings
- « Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, and Claude Haiku 5.5 include safety classifiers that can decline a request… you receive a normal response, not an error, with `stop_reason: "refusal"` ». — [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)
- Catégories, avec leur facturation quand le refus tombe avant toute sortie :
  - `cyber` : non facturé ;
  - `bio` : facturé ;
  - `frontier_llm` : facturé ;
  - `reasoning_extraction` : facturé ;
  - `general_harms` (« a usage-policy area outside the four named categories. Benign work can also trigger this category ») : non facturé ;
  - `category: null` : non facturé.

  Un refus compte dans les rate limits dans tous les cas. — [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)
- Un refus en cours de flux est facturé : entrée plus sortie déjà produite. La sortie partielle doit être jetée. — [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)
- Classifieurs selon le modèle :
  - Opus 5.5 : cyber, bio et reasoning_extraction ;
  - Sonnet 5.5 : cinq catégories, dont general_harms. Le repli serveur ne retente que cyber et frontier_llm (vers Sonnet 5), pas bio, reasoning_extraction ni general_harms ;
  - Haiku 5.5 : cyber, bio, frontier_llm, general_harms, et aucun repli serveur ni crédit de repli.

  Source : documentation de référence du skill claude-api ([Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)) ; pour Haiku, confirmé par la page officielle : « Claude Haiku 5.5 has no server-side fallback ».
- Repli côté serveur : `fallbacks: "default"` avec la bêta `server-side-fallback-2026-07-01`, uniquement sur l'API Claude et sur Google Cloud (Anthropic managed). « For categories with no recommended fallback, the refusal stands ». Indisponible en Batch. — [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)
- Classifieur (catégorie renseignée) et refus du modèle lui-même passent tous deux par `stop_reason: "refusal"`. `stop_details.category` indique de quel cas il s'agit. — documentation de référence du skill claude-api ([Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback))
- Pour `reasoning_extraction`, les prompts qui demandent un champ `reasoning`/`thinking` dans un JSON ou une balise `<thinking>` sont des déclencheurs connus. « This category has no recommended fallback model, so change the prompt ». — [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)
- Anthropic facture certains refus précisément « To disrupt attempts to circumvent Anthropic's safeguards at scale ». — [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)
- Politique d'usage, en vigueur au 12 novembre 2026 : interdit d'« Infringe, misappropriate, or violate the intellectual property rights of a third party » et de « Plagiarize or submit AI-assisted work without proper permission or attribution ». Elle n'emploie ni « copyright » ni « trademark » et ne contient aucune règle propre à l'analyse d'images fournies par l'utilisateur. Elle interdit en revanche la reconnaissance faciale et la catégorisation biométrique. — [Anthropic Usage Policy](https://www.anthropic.com/legal/aup)
- Conditions commerciales : le client « represents and warrants that it has all rights and permissions required to submit Inputs to the Services » (L.1). Anthropic cède au client ses droits sur les sorties (B). L'indemnisation en propriété intellectuelle (K.1) exclut les réclamations nées des entrées fournies par le client ou de ce que le client « knows or reasonably should know violates or infringes the rights of others » (K.3). — [Commercial Terms](https://www.anthropic.com/legal/commercial-terms)
- Sonnet 5.5 « declines fewer benign requests » que Sonnet 5, d'après la doc de migration. — documentation de référence du skill claude-api ([Migrating to Claude Sonnet 5.5](https://platform.claude.com/docs/en/about-claude/models/migration-guide))

### Inferences
- **[Avis]** Le test (un essai par modèle, dans Claude Code, donc avec le prompt système de Claude Code et non celui du produit) ne permet pas de conclure que Sonnet refuse plus qu'Opus. Les classifieurs et le comportement du modèle sont probabilistes. Il faut refaire le test sur l'API avec le vrai prompt système du produit (rôle : aide à l'apprentissage du dessin à partir d'une image fournie par l'utilisateur, sans reproduction ni redistribution de l'œuvre), N = 20 à 50 cases par modèle et 3 essais chacune, en relevant `stop_reason` et `stop_details.category`.
- **[Avis]** Si un refus arrive avec `category: null` ou sous forme de texte de refus (`end_turn` avec un message de refus), c'est un refus du modèle et non du classifieur : le repli serveur ne s'appliquera pas.
- **[Avis]** Ce qui est légitime :
  - un prompt système qui décrit honnêtement le produit (contexte, pas consignes de contournement) ;
  - une attestation des droits par l'utilisateur à l'envoi, puisque le client garantit ses droits sur les entrées ;
  - le repli `fallbacks: "default"`, mécanisme officiel, sur Opus et Sonnet 5.5.
- **[Avis]** Ce qui est exclu : reformuler la requête refusée pour la faire passer, masquer ou altérer l'image pour tromper le classifieur, ou essayer d'autres modèles jusqu'à obtenir un oui en dehors du mécanisme officiel.
- **[Avis]** Côté produit, un refus doit être affiché clairement (« Cette case n'a pas pu être analysée ») et ne pas être débité au client. Pour `general_harms` ou `null`, le refus avant sortie n'est pas facturé par Anthropic : le coût d'un refus précoce est presque nul. Un refus en cours de flux, au milieu d'une boucle, est payé.
- **[Avis]** Pour le choix du modèle : Opus 5.5 dispose d'un repli serveur et a accepté au test ; Haiku 5.5 n'a ni repli ni crédit. Router de gros volumes vers Haiku ou Sonnet n'a de sens qu'après avoir mesuré leur taux de refus sur le corpus.

### Gaps
- Aucune documentation officielle ne dit comment les classifieurs ou les modèles traitent une image d'œuvre protégée fournie par l'utilisateur pour une analyse ou un tutoriel. Je n'ai trouvé aucun taux de refus publié par modèle pour ce cas.
- Je n'ai pas vérifié si la catégorie `general_harms` couvre la propriété intellectuelle. La doc dit seulement « outside the four named categories ».

## 9. Synthèse : liste chiffrée des leviers (vue d'ensemble)

### Takeaway
Avec le cache bien fait, un effort réglé, des crops ciblés et un prétraitement Python, une analyse sur Opus 5.5 devrait coûter de l'ordre de 1 à 2 $ pour une case chargée, sous l'objectif de 4,5 $, y compris sur la case entière. C'est une estimation à valider par mesure. Sonnet 5.5 diviserait encore ce coût par deux, si sa qualité et son taux de refus tiennent.

### Cited Findings
- Ordre recommandé par Anthropic : d'abord les gains gratuits (cache, entrées allégées, boucle propre, sorties courtes, Batch), puis les compromis (budgets, effort, choix du modèle, plusieurs modèles). Comparer le coût par tâche terminée, pas par token. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- `max_tokens` : un plafond trop bas renchérit la tâche (Fable 5.2 : 27,96 $ par tâche résolue à 16 384 tokens, contre 24,42 $ à 64 000). — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Donner au modèle la notion du temps : 7 à 47 % de temps en moins pour quelques points de score. Sur Opus 5.5 en effort medium, −60 % de coût et −4,1 points dans un cas. — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)

### Inferences
- **[Avis]** Tableau des leviers. Les économies sont des estimations du chercheur, à partir des chiffres cités plus haut et du modèle de la section 2.

  | Levier | Économie attendue | Risque qualité | Sources |
  | --- | --- | --- | --- |
  | Cache (préfixe stable, ajout en fin, image envoyée une fois) | −70 à −85 % sur l'entrée de la boucle | Nul | §2 |
  | Effort Opus 5.5 low ou medium plutôt que high (low, puis high en cas d'échec) | −25 à −60 % sur la sortie | Faible à moyen ; vérifier que les crops sont bien appelés | §1, §4 |
  | Prétraitement Python (segmentation, bulles, mesures en code), moins de tours | −30 à −50 % (de 30 à 15 tours : −53 %) | Moyen si la segmentation se trompe | §6 |
  | Crops ciblés au lieu d'overlays pleine case | −5 à −15 % | Faible | §5 |
  | Sortie JSON compacte et sorties structurées (pas de tour de correction) | −10 à −20 % sur la sortie | Faible | §6 |
  | Légendes et vérification sur Sonnet ou Haiku 5.5 | −5 à −15 % du total | Faible (texte seul) ; pas de cache partagé | §4 |
  | Toute la boucle sur Sonnet 5.5 | −50 % au prix unitaire | Inconnu : à mesurer (vision −1,7 point en moyenne, −6,6 points en raisonnement chez Roboflow ; refus observé) | §4, §8 |
  | Batch | −50 % sur les étapes différables seulement | Nul, mais latence de 1 à 24 h | §3 |
  | Réutilisation par pHash | −100 % par reprise | Nul si l'identité est quasi exacte | §7 |
  | Fable 5.2 | +100 % au prix unitaire | — | §1 |
  | Fast mode | +100 % | — | §1 |

- **[Avis]** Ordre de tests : (1) instrumenter `usage` sur 10 cases ; (2) activer le cache ; (3) balayer l'effort ; (4) ajouter le prétraitement ; (5) comparer Sonnet 5.5 sur un jeu noté, en mesurant aussi le taux de refus.

### Gaps
- Toutes les économies du tableau viennent de benchmarks de code ou de recherche, ou du modèle du chercheur. Aucune n'a été mesurée sur la tâche « case de manga ». Un jeu d'évaluation propre au projet, avec cases notées, est indispensable avant tout engagement de prix.
