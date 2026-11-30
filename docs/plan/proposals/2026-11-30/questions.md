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
