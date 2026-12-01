# Absent du plan M1 (proposition du 2026-11-30)

Ce que le plan M1 ne construit pas, délibérément, et ce qui le ferait entrer dans un plan.

## Lot à part

| Absent | Condition qui le ferait entrer |
|---|---|
| Le reste du vérificateur automatique de P1(a) : chaque repère sur l'encre ou à moins de 0,2 cm, chaque position écrite égale à la mesure sur le trait. Le décompte des pixels d'encre non dessinés et l'absence de pixel ajouté sont dans M1.10. | Un lot à part, spécifié (exigences et cas d'acceptation adoptés par Grégory) puis planifié **avant B4** (notation des cases 1 et 2, semaine 4), sur les heures facultatives (décision Q2 ; product.md §5 ; technical.md §7). |

## Autres lots de l'appétit 1

Tâches de Grégory ou lots hors du périmètre des specs adoptées (product.md §5).

| Absent | Condition qui le ferait entrer |
|---|---|
| **A1** : règle de choix des cases, grille de notation et seuils des portails, datés avant tout résultat | Aucune : tâche de Grégory (semaine 1), sans code. |
| **A2**, hors de la vérification de Forminit (M1.1) : repérer 3 ou 4 communautés de dessin francophones, leurs règles d'autopromotion et leur taille | Aucune : tâche de Grégory (semaine 1). Les canaux retenus deviennent les valeurs `ref` des liens de suivi, sans changement de code. |
| **A3** : noter Goku v2 et Itachi avec la grille | Aucune : tâche de Grégory (semaine 1). |
| **A4, première moitié** : assembler le dossier d'analyse (case, consigne, principes, format d'analyse, outils, moteur) | Une spec de l'assemblage, si Grégory veut l'automatiser ; sinon tâche de Grégory. La copie du moteur figé est M1.12. |
| **B2**, **B2'** et **B3** : les analyses de l'exemple et des cases 1 à 5, la notation de l'exemple | Aucune : analyses lancées par Grégory dans son Claude Code. L'extrait de l'exemple noté entre dans la page par M1.21. |
| **B4** : noter les cases 1 à 5 | Aucune : tâche de Grégory. Le vérificateur P1(a) complet doit exister avant (lot à part ci-dessus). |
| **B5, relance** : relancer l'analyse de la case 1 avec le moteur figé (0,5 h d'attention) | Aucune : tâche de Grégory ; le script de stabilité est M1.24 et M1.25. |
| **C2** : diffusion dans les communautés, un lien de suivi par communauté | Aucune : tâche de Grégory (semaine 4). |
| **C3** : deux échanges de 20 minutes | Aucune : tâche de Grégory (semaine 6). |
| **D1** : composition dans le navigateur (Pyodide) | Facultatif ; une spec à part si Grégory dispose d'heures en plus, utile seulement pour l'architecture du service (pitch §2). |
| **D2** : essai du kit dans l'appli Claude | Une spec du chargement du dossier d'analyse comme skill, si l'essai demande du code ; sinon tâche de Grégory (semaine 5). |
| Bilan des cinq portails et tableau de décision | Aucune : semaine 6, écrit par Grégory. |
| Typage du code hérité et passage aux noms du glossaire (`ink` → `encre`, `lines` → `trait`, `small` → `hachure`) | Après le gel du moteur, dans un plan ultérieur (technical.md §2). |

## Écarté par technical.md §7

| Absent | Condition qui le ferait revenir |
|---|---|
| Encaissement, précommande, prix libre, micro-entreprise | Lignes 7 ou 8 du tableau de décision, dans l'appétit 2 (no-go 1). |
| Analyse de la case de quelqu'un d'autre | Appétit 2 (no-go 2). |
| Case protégée publiée, ou page tirée d'une case protégée | Une licence (no-go 3). |
| Clé d'API, nom de domaine, avocat, publicité payante | Appétit 2, sur décision de Grégory (no-go 4). |
| Page de commande réelle, serveur, Stripe | Ligne 8 (no-go 5). |
| Distribution du kit | Lignes 2, 6 ou 7 (no-go 6). |
| Points posés à la main, images générées, mineurs, galerie, plusieurs personnages, trames, couleur | Une demande explicite des futurs utilisateurs (no-go 7). |
| Profil TypeScript (pnpm, tsc, Vitest, oxlint, Prettier, dependency-cruiser) | L'appétit 2 choisit TypeScript pour un service web (ADR-0003). |
| Composition dans le navigateur (Pyodide, D1) | Facultatif ; utile seulement pour l'architecture du service. |
| Version du moteur inscrite dans le dossier d'analyse et vérifiée par le script de stabilité | Une relance faite avec un autre moteur que le moteur figé (décision Q11). |
