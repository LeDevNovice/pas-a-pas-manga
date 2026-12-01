# Questions ouvertes — brouillon des specs du 2026-11-30

Aucune question ouverte : toutes ont été tranchées le 2026-11-30 (section « Décisions »).

## À faire, sans question

- Avant la semaine 3 : relever `cleanupPeriodDays` dans `~/.claude/settings.json`, sinon Claude Code
  efface les journaux de plus de 30 jours à son démarrage (technical.md §6).

## Décisions

- **Q1** (conversation 2026-11-30) : Python partout (ADR-0003, ADR-0004 acceptés) et profil TypeScript retiré ; appariement un à un qui maximise les paires < 0,5 cm puis minimise la somme, à l'échelle moyenne (REQ-40, REQ-41) ; part calculée sur les paires, P1(c) inchangé (REQ-42).
- **Q2** (conversation 2026-11-30) : le reste du vérificateur automatique de P1(a) (repères à 0,2 cm, positions écrites) est un lot à part, spécifié et planifié avant B4, sur les heures facultatives ; hors de ce brouillon.
- **Q3** (conversation 2026-11-30) : B1 inclut REQ-14 (compteur calculé sur ce que les étapes dessinent vraiment, aplats compris) et REQ-17 (chaque morceau d'aplat dessiné, quelle que soit sa taille) ; le « 0 px » d'Itachi ne vaut pas preuve.
- **Q4** (conversation 2026-11-30) : le code hérité est exempté du mode strict de mypy (réglage par module), typé et renommé plus tard ; son entrée dans src/ (commit refactor: et tests de caractérisation) se compte à part, avant les 5 h de B1.
- **Q5** (conversation 2026-11-30) : fausse porte en français seulement (REQ-38, CA-38, nouveaux) ; A2 ne retient que des communautés francophones ; l'exemple de CA-27 passe de reddit-arthelp à discord-manga.
- **Q6** (conversation 2026-11-30) : estimation basse acceptée, sans calibrage ni borne haute ; le bilan rappelle que P2 est une borne basse, surtout près des seuils.
- **Q7** (conversation 2026-11-30) : Forminit (AWS Irlande, UE ; 100 réponses/mois, 1 formulaire, gratuit), ADR-0007 accepté ; offre et hébergement revérifiés en A2 avant la mention RGPD.
- **Q8** (conversation 2026-11-30) : l'agent proposera un brouillon de docs/specs/design.md (texte de la page) à adopter avant C1 ; l'exemple noté se montre par un extrait de son pas-à-pas et sa note (REQ-20, CA-20, CONTEXT.md).
- **Q9** (conversation 2026-11-30) : toutes les précisions restent obligatoires (REQ-26) ; prix accepté en nombre libre, en euros, sans liste (REQ-39 et CA-39, nouveaux).
- **Q10** (conversation 2026-11-30) : lecture stricte : aucun nom de série dans le texte de la fausse porte, Pepper&Carrot compris ; le crédit nomme David Revoy, la licence et un lien vers l'œuvre (REQ-32, REQ-33, CA-32, CA-33).
- **Q11** (conversation 2026-11-30) : le moteur figé est copié dans le dossier d'analyse après B1, avant la première analyse de la semaine 3 ; la version du moteur n'est ni inscrite ni vérifiée par B5.
- **Q12** (conversation 2026-11-30) : date fixe de suppression des e-mails : au plus tard le 30 juin 2027, valable pour tout bilan après le 31 décembre 2026 (REQ-31, CA-31, technical.md §6).
- **Q13** (conversation 2026-11-30) : pour P4, une visite est un visiteur unique de GoatCounter, pas une page vue (CONTEXT.md, technical.md §4.4).
- **Q14** (conversation 2026-11-30) : toutes les propositions de détail validées en bloc (coût, moteur, fausse porte, stabilité, commun, dont le classement des attributs de qualité) ; ADR-0006 accepté.
- **Hors questions** (conversation 2026-11-30) : architecture de technical.md §2 adoptée (paquet `pas_a_pas`, cœur pur, `site/`) ; ADR-0005 accepté (page statique sans construction, GitHub Pages) ; script de coût lancé juste après chaque analyse (technical.md §6).

---

# Questions ouvertes — plan du milestone M1 (`plan.json`, 2026-11-30)

Aucune ne bloque la planification : chacune porte sur une ligne précise et propose un défaut. Aucune
exigence n'a été réécrite. Aucune contradiction entre deux documents adoptés n'empêche de planifier ;
QP3, QP4 et QP5 sont des écarts entre un document et un fichier du dépôt.

- **QP1 — REQ-19 n'existe pas.** `docs/requirements.md` passe de REQ-18 à REQ-20. Les exigences de
  l'appétit sont donc 46 (REQ-01 à REQ-18, REQ-20 à REQ-47), toutes citées par une ligne ; aucune
  ligne ne cite REQ-19. *Défaut* : trou voulu, rien à faire (un identifiant n'est jamais renuméroté).
- **QP2 — D'où vient l'extrait de l'exemple noté ?** REQ-20, REQ-32 et REQ-33 demandent un extrait du
  pas-à-pas de l'exemple et sa note, produits par B2 et B2' (hors du périmètre). *Défaut* : ligne
  humaine M1.21, où Grégory dépose l'extrait et la note dans `site/exemple/` sous la forme que fixe
  `design.md` ; M1.22 les intègre. À confirmer, ou à remplacer par une autre forme de livraison.
- **QP3 — La CI n'installe pas le navigateur de Playwright.** ADR-0004 (Conséquences) prévoit
  `playwright install` en local et en CI ; `.github/workflows/ci.yml` ne le fait pas, et
  `commands.check` lance les tests de bout en bout. *Défaut* : ligne humaine M1.15 (fichier qui
  appartient à Grégory), avant le premier test de la fausse porte (M1.16). En local, l'agent installe
  Chromium dans sa session, sans rien committer ; le hook pre-push de Grégory en a besoin aussi.
- **QP4 — Docstring des tests de caractérisation.** `src/AGENTS.md` veut que la première ligne de la
  docstring de *chaque* test commence par l'identifiant d'exigence qu'il prouve ; les tests de
  caractérisation de M1.5 (technical.md §2, §5) ne prouvent aucune exigence. *Défaut* : leur
  docstring commence par « Caractérisation : » ; `requirements-check.mjs` n'en est pas gêné. Sinon,
  Grégory précise `src/AGENTS.md` avant M1.5.
- **QP5 — Ruff sur le code hérité.** technical.md §2 et ADR-0004 n'exemptent le code hérité que du mode
  strict de mypy. Or ce code enfreint les règles retenues (`import json, math, numpy as np, cv2`,
  instructions séparées par `;`) et le format de Ruff, que `commands.check` vérifie. Options :
  (a) formater et corriger le code copié dans le commit `refactor:`, comportement gardé par les tests
  de caractérisation ; (b) l'exempter de Ruff par fichier dans `pyproject.toml`, comme pour mypy, en
  attendant son typage. *Défaut proposé* : (b), le moins coûteux et cohérent avec l'exemption de mypy.
  À trancher avant M1.5.
- **QP6 — Comment le moteur figé arrive-t-il dans le dossier d'analyse ?** technical.md §2 demande que
  les outils restent lançables tels quels depuis le dossier d'analyse (`python3 outils/<outil>.py`),
  alors que dans le paquet le moteur dépend de `pas_a_pas.analyse` (import de paquet). *Défaut* : M1.5
  choisit le schéma d'import et la procédure de copie (skill `decide`, noté dans le commit et la note
  de progrès) ; M1.12 suit cette procédure. Grégory peut aussi imposer une forme dès maintenant
  (par exemple : le paquet copié entier, `outils/*.py` réduits à des lanceurs).
- **QP7 — Où vit la liste des séries de CA-33 ?** Le test de REQ-33 a besoin de « la liste des séries
  tenue par Grégory » (au moins celles de la règle de choix et de `docs/cadrage/00-capture.md`). La
  règle de choix s'écrit en A1. *Défaut* : Grégory fournit un fichier de test (par exemple
  `tests/fausse_porte/series.txt`) avant M1.22 ; dépôt public, donc à lui de juger s'il veut y montrer
  les séries de ses cases.
