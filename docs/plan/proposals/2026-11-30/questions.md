# Questions ouvertes — brouillon des specs du 2026-11-30

Classées par le travail à refaire si la réponse proposée est fausse. Chacune dit ce qu'elle bloque.

## Q1. Les choix que tu m'as délégués : les adoptes-tu ?

Le 2026-11-30, tu m'as laissé deux décisions, « à l'état de l'art du software craftsmanship et
conformes au projet ». Ce que j'ai retenu, à valider ou corriger :

- **Langage** (ADR-0003, ADR-0004) : tout en Python 3.14 (uv, Ruff, mypy strict, pytest,
  pytest-playwright), et **retrait du profil TypeScript** du dépôt pour l'appétit 1. Raisons : le moteur
  et ses outils sont déjà en Python, B5 réutilise sa règle d'échelle, le kit et Pyodide restent en
  Python, et rien de l'appétit 1 n'est écrit en TypeScript.
- **Appariement des repères** (REQ-40, REQ-41, technical.md §4.6) : appariement un à un qui maximise
  d'abord le nombre de paires à moins de 0,5 cm, puis minimise la somme des distances ; distance en cm à
  la moyenne des deux échelles, pour que l'ordre des dossiers ne change rien. Apparier par le nom serait
  fragile (l'IA nomme librement). Minimiser seulement la somme peut faire échouer une relance stable
  (CA-47).
- **Ce que je n'ai pas changé** : la part se calcule sur les paires, les « repères communs » de P1(c)
  (REQ-42). Le pitch interdit de réécrire un portail. Limite à connaître : une relance qui ne poserait
  que 2 repères, bien placés, serait « stable ». Si tu veux diviser plutôt par le nombre de repères de
  l'analyse qui en a le plus, c'est une modification de P1 : à toi de la décider et de la dater.

**Bloque** : tout le plan (pile, harnais, CI) pour le langage ; B5 pour l'appariement.

## Q2. Qui construit le reste du vérificateur automatique de P1(a) ?

P1(a) exige pour chaque case : 100 % de l'encre couverte, 0 pixel ajouté, chaque repère sur l'encre ou
à moins de 0,2 cm, chaque position écrite égale à la mesure sur le trait. Les deux premiers points sont
ici (REQ-13, REQ-14, REQ-17). Les deux derniers n'apparaissent dans aucun lot du pitch.

**Bloque** : P1, donc les lignes 1, 4 et 8 du tableau de décision. Pas ces specs.

## Q3. Le compteur actuel de « 0 px non couvert » ne voit pas les aplats

À la lecture de `moteur.py` et `construire.py` : le compteur exclut tous les pixels d'aplat du calcul,
et les morceaux d'aplat de moins de 80 px ne sont donnés à aucune partie ; `construire.py` ne les
dessine que s'ils sont à 3 px près d'un aplat dessiné. Un morceau isolé peut donc disparaître du
pas-à-pas sans que le compteur bouge. De plus, les coupes d'Itachi, rangées dans `a_omettre`, sont
retirées du personnage, donc jamais comptées. Le « 0 px » d'Itachi ne prouve pas que tout a été dessiné.
Les lignes de séparation créeront justement de petits morceaux : REQ-14 et REQ-17 redéfinissent le
compteur et la règle sur ce que les étapes dessinent vraiment.

**Bloque** : B1 (portée du changement du moteur) ; la lecture de P1(a) sur Itachi.

## Q4. B1 tient-il en 5 h avec le harnais ?

Avant B1, le moteur et ses outils entrent dans `src/` avec des tests de caractérisation (sur une case
synthétique : la case d'Itachi est protégée et ne peut pas entrer dans le dépôt public). Ce code hérité
n'a ni annotations de types ni noms du glossaire ; le rendre conforme à mypy strict prend du temps.
Deux options : (a) l'exempter du mode strict (réglage par module de mypy) et le renommer plus tard ;
(b) le typer avant B1. Je propose (a). Ces lignes comptent-elles dans les 5 h de B1, ou à part ?

**Bloque** : le découpage du plan de la semaine 2.

## Q5. La fausse porte en français seulement ?

Le pitch écrit l'aveu en français. La recherche 10 (docs/cadrage/02-recherche.md R10 §5) vise des
serveurs Discord francophones, mais cite aussi r/arthelp, anglophone. J'ai supposé une page en
français. Si A2 retient une communauté anglophone, faut-il une version anglaise ?

**Bloque** : C1 (texte, tests), C2.

## Q6. Le coût des journaux est-il assez juste pour P2 ?

Les journaux de Claude Code écrivent une requête sur plusieurs lignes, et le nombre de tokens de sortie
y reste partiel, jusqu'à deux fois sous la réalité selon un rapport public
(https://github.com/anthropics/claude-code/issues/27361). Le script prend la dernière ligne de chaque
requête : c'est une estimation basse. Faut-il la calibrer (par exemple sur une analyse dont tu relèves
la consommation affichée par Claude Code), ou l'accepter et le dire dans le bilan ?

**Bloque** : la lecture de P2 près des seuils de 4,5 $ et 6,7 $. Pas le script.

## Q7. Quel service de formulaire ?

Prévu par le pitch en A2 (ADR-0007). Proposé par défaut : un service hébergé dans l'UE avec un point
d'envoi, Forminit en tête si son offre gratuite suffit.

**Bloque** : la mention RGPD (REQ-29), le format de l'envoi, CA-29.

## Q8. Le texte de la page n'existe pas encore

La promesse, les libellés, les messages de confirmation et d'échec, la présentation de « l'exemple
noté » (la note de la grille ? un extrait du pas-à-pas ?) ne sont pas dans le matériau. Ils vont dans
`docs/specs/design.md`, à écrire (ou à me faire proposer).

**Bloque** : C1.

## Q9. Toutes les précisions obligatoires ?

REQ-26 refuse un envoi sans e-mail, case voulue, prix accepté ou abonnement, pour rester au niveau
« e-mail avec précisions » de R10 §4. C'est plus de friction : un visiteur qui ne remplit que l'e-mail
n'est pas compté du tout. Le prix accepté est-il un nombre libre ou une liste de choix ?

**Bloque** : C1 (formulaire), lecture du numérateur de P4.

## Q10. « Aucun nom de série » vise-t-il seulement les séries protégées ?

La licence CC BY 4.0 de l'exemple se crédite par le nom de l'auteur ; j'ai lu la règle du pitch comme
« aucun nom de série protégée » (REQ-33), ce qui laisse citer Pepper&Carrot dans le crédit.

**Bloque** : REQ-32, REQ-33.

## Q11. Le dossier d'analyse et le moteur figé

Le dossier d'analyse est préparé en semaine 1 (A4) ; le moteur n'est figé qu'à la fin de la semaine 2
(B1). Proposé : remettre le moteur figé dans le dossier avant la première analyse de la semaine 3.
Faut-il aussi y inscrire la version du moteur, pour que le script de stabilité refuse deux analyses
faites avec des moteurs différents ? Je l'ai laissé hors du brouillon (technical.md §7).

**Bloque** : la préparation du dossier d'analyse, B5.

## Q12. La date du bilan

La mention RGPD doit annoncer une date de suppression (REQ-31), au plus tard 6 mois après le bilan. Le
pitch ne date pas le début de l'appétit 1.

**Bloque** : le texte de la mention RGPD.

## Q13. Qu'est-ce qu'une « visite » pour P4 ?

Le seuil de P4 est de 200 visites ciblées. GoatCounter compte des pages vues et des visiteurs uniques :
lequel des deux est le dénominateur ?

**Bloque** : le calcul de P4. Pas la page.

## Q14. Propositions de détail, à valider en bloc

Chacune est marquée `(proposed)` dans le brouillon :

- **Coût** : tarif par modèle plutôt que tout au prix d'Opus (REQ-04) ; table des tarifs datée et
  affichée (REQ-05) ; arrêt sur modèle inconnu (REQ-06) ; arrêt sans journal (REQ-07) ; lignes sans
  tokens ignorées (REQ-09) ; journaux retrouvés par leur dossier de travail (REQ-01, technical.md §4.2) ;
  écriture de cache au tarif 5 min quand le détail manque (§4.2) ; sous-agents comptés (REQ-02).
- **Moteur** : format `separations` (technical.md §4.1) ; tracé de 1 px en connexité 4 ; égalité de
  distance tranchée pour le plus grand morceau (REQ-12) ; refus d'une ligne à un point (REQ-15) ; aplat
  laissé entier si la ligne ne le coupe pas (REQ-18) ; nom de l'étiquette `moteur-fige-1` (§6).
- **Fausse porte** : canal `direct` (REQ-37) ; inscription qui porte le canal (REQ-27) ; confirmation
  et échec affichés (REQ-34, REQ-35), délai de 10 s ; liens de suivi `?campaign=…&ref=…` (ADR-0006).
- **Stabilité** : nouveau dossier d'analyse pour la relance (product.md §3.4) ; arrêt si les cases
  diffèrent (REQ-45) ; cadres affichés s'ils diffèrent (REQ-46) ; arrêt sans repère (REQ-47) ; repères
  sans paire listés (REQ-44).
- **Commun** : erreurs en français sur la sortie d'erreur (technical.md §4.5) ; noms de code en
  `snake_case` français (CONTEXT.md) ; classement des attributs de qualité (technical.md §1.1).

**Bloque** : rien en particulier ; chaque refus se corrige dans le fichier cité.

## À faire, sans question

- Avant la semaine 3 : relever `cleanupPeriodDays` dans `~/.claude/settings.json`, sinon Claude Code
  efface les journaux de plus de 30 jours à son démarrage (technical.md §6).
