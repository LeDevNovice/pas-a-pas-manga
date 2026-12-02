# ADR-0011 — Boucle d'analyse écrite à la main sur l'API Messages, SDK `anthropic`

- **Status**: Proposed (2026-12-02)
- **Date**: 2026-12-02
- **Sources**: `docs/cadrage/appetit-2/03-pitch.md` §3 calendrier, M3 « la boucle d'agent écrite sur
  l'API, avec cache et effort réduit » ; `docs/cadrage/appetit-2/02-recherche.md`, « Le cache coupe 70 à
  85 % » et sa recommandation ; documentation de l'API relevée le 2026-12-02 (référence `claude-api`
  embarquée dans Claude Code) : Opus 5.5 (`claude-opus-5-5`, 4 $ / 20 $ par million de tokens, lecture de
  cache 0,20 $), réflexion adaptative toujours active, effort dans `output_config.effort` avec `medium`
  par défaut, `tool_choice` forcé refusé (400), budget de tâche bêta `task-budgets-2026-03-13` (minimum
  20 000 tokens), `stop_reason: "refusal"` avec `stop_details`, repli serveur `fallbacks` en option ;
  REQ-70 à REQ-76.

## Context

L'analyse tourne aujourd'hui dans Claude Code, où l'IA appelle les outils Python du dossier d'analyse
(Itachi : 161 appels d'outils). Le service doit refaire cette boucle sur l'API, en maîtrisant le cache
(préfixe identique, image une seule fois), le nombre de tours, le plafond et le refus. Attributs :
exactitude, puis coût par analyse, puis coût de réalisation.

## Decision

Une boucle écrite à la main avec le SDK Python `anthropic` sur `POST /v1/messages`, en streaming :
système figé et outils triés en tête (cache), case en base64 dans le premier message, outils du moteur et
du prétraitement exposés comme outils client à schéma strict (`strict: true`), `tool_choice` automatique,
sortie finale validée contre le format d'analyse v2. Effort `low` ou `medium` tranché par M3 ; budget de
tâche bêta pour que le modèle se règle, plus les limites dures de REQ-74 et REQ-76 tenues par la boucle.
Le paramètre `fallbacks` n'est pas envoyé : un refus arrête l'analyse (REQ-75, question Q3). Version du
SDK épinglée par `uv.lock`, vérifiée dans la ligne qui écrit la boucle.

## Options rejected

- **Tool Runner du SDK (bêta)** : moins de code, mais la boucle doit compter le coût à chaque tour,
  arrêter au plafond et au délai, et garder un préfixe stable ; ses crochets le permettent, avec une
  dépendance bêta de plus pour un gain de quelques dizaines de lignes.
- **Managed Agents** : Anthropic héberge la boucle et un conteneur, mais garde l'historique des sessions
  jusqu'à suppression et copie la case dans un conteneur distant, contre l'argument de copie transitoire ;
  coût de session en plus des tokens.
- **Claude Agent SDK (le harnais de Claude Code)** : le plus proche de l'analyse actuelle, mais un
  système et des outils génériques volumineux (coût par tour), un accès shell à sécuriser sur le service.
- **Batch API** : −50 %, mais une boucle de N tours devient N lots, des heures, et 29 jours de
  conservation (no-go 7).

## Consequences

- Plus simple : chaque tour est visible et compté, le cache se vérifie par `cache_read_input_tokens`, la
  même boucle sert à M3 sur le poste et au service.
- Plus difficile : la boucle (outils, erreurs d'outil, flux, reprise sur 429/5xx) est notre code à tester,
  avec un modèle simulé ; les fonctions bêta (budget de tâche) peuvent changer.

## Revisit if

M3 montre une médiane au-dessus de 4,5 $ malgré le cache et l'effort bas ; ou un refus apparaît pendant
M3 ou la recette (décision de Grégory) ; ou le budget de tâche quitte la bêta avec une autre forme.
