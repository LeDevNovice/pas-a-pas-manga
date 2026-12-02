# Exigences (propriété de Grégory)

Une règle testable par identifiant, dans les mots du glossaire (`CONTEXT.md`). Un identifiant n'est
jamais réutilisé ni renuméroté. Chaque identifiant cité par une ligne de plan terminée doit être nommé
par au moins un test (`scripts/harness/requirements-check.mjs`).

**Périmètre de ce brouillon** : l'appétit 1 du pitch v4.2, limité à A4 (script de coût), B1 (lignes de
séparation), C1 (fausse porte) et B5 (script de stabilité) (source : conversation 2026-11-30). Les cas
d'acceptation sont dans `specs/product.md` §4.

Marqueurs : `(source : <document>)` = tiré du matériau ; `(source : conversation <date>)` = tranché
par Grégory ce jour-là (décisions notées dans `plan/proposals/2026-11-30/questions.md`). Le
2026-11-30, Grégory a délégué deux choix à l'agent (langage, appariement des repères), puis les a
adoptés (source : conversation 2026-11-30).

## Coût d'une analyse (A4)

- **REQ-01** Quand Grégory lance le script de coût sur un dossier d'analyse, le script de coût doit
  afficher le coût estimé, en dollars US, des requêtes des journaux dont le dossier de travail est ce
  dossier d'analyse.
  (source : docs/cadrage/03-pitch.md §2 A4 et §3 « Où les analyses tournent » ; docs/cadrage/02-recherche.md R10 §1, conséquence 2 ;
  correspondance par dossier de travail : conversation 2026-11-30)
- **REQ-02** Le script de coût doit compter les requêtes des journaux des sous-agents lancés pendant
  les sessions de ce dossier d'analyse. (source : conversation 2026-11-30 ; l'analyse d'Itachi a elle-même été confiée à un
  sous-agent, docs/cadrage/02-recherche.md R7 ; les sous-agents ont leur propre journal,
  https://www.dash0.com/guides/claude-code-logs)
- **REQ-03** Le script de coût doit compter une seule fois une requête que le journal enregistre sur
  plusieurs lignes.
  (source : https://github.com/anthropics/claude-code/issues/27361, une ligne par bloc de contenu)
- **REQ-04** Le script de coût doit valoriser chaque catégorie de tokens au tarif du modèle qui a
  produit la requête. (source : conversation 2026-11-30 ; le pitch, docs/cadrage/03-pitch.md §3, applique le prix d'API d'Opus
  5.5 à tous les tokens ; un sous-agent peut tourner sur un autre modèle)
- **REQ-05** Le script de coût doit afficher la date et la source de la table des tarifs utilisée. (source : conversation 2026-11-30)
- **REQ-06** Si une requête nomme un modèle absent de la table des tarifs, alors le script de coût doit
  s'arrêter sans afficher de coût, avec un message qui nomme ce modèle. (source : conversation 2026-11-30)
- **REQ-07** Si aucun journal n'a ce dossier d'analyse pour dossier de travail, alors le script de coût
  doit s'arrêter avec un message qui nomme le dossier d'analyse et le dossier de journaux parcouru. (source : conversation 2026-11-30)
- **REQ-08** Quand Grégory lance le script de coût sur plusieurs dossiers d'analyse, le script de coût
  doit afficher la médiane de leurs coûts estimés.
  (source : docs/cadrage/03-pitch.md §3, portail P2, « le coût médian estimé des cases analysées »)
- **REQ-09** Le script de coût doit ignorer les lignes de journal dont tous les compteurs de tokens sont
  nuls. (source : conversation 2026-11-30 ; évite l'arrêt de REQ-06 sur des lignes sans consommation)

## Lignes de séparation dans le moteur (B1)

- **REQ-10** Là où une analyse déclare des lignes de séparation, le moteur doit découper chaque aplat
  qu'une ligne de séparation coupe en morceaux d'aplat disjoints.
  (source : docs/cadrage/03-pitch.md §2 B1 ; docs/cadrage/test-aveugle-itachi/README.md, « Limites »)
- **REQ-11** Le moteur doit attribuer chaque morceau d'aplat à la partie qui contient la plus grande
  part de ce morceau.
  (source : docs/cadrage/test-aveugle-itachi/SCHEMA.md, règle « le contour d'un aplat noir est dessiné avec la partie qui contient la plus grande part de cet aplat »)
- **REQ-12** Le moteur doit rattacher chaque pixel d'encre situé sous une ligne de séparation au morceau
  d'aplat voisin le plus proche, et au plus grand des morceaux à égalité de distance.
  (source : docs/cadrage/03-pitch.md §3, « les étapes couvrent 100 % de l'encre » ; règle d'égalité : conversation 2026-11-30)
- **REQ-13** Le moteur doit dessiner les traits et les aplats du pas-à-pas uniquement sur des pixels
  d'encre de la case.
  (source : docs/cadrage/03-pitch.md §3, « sans aucun pixel ajouté » ; portail P1(a))
- **REQ-14** À la fin de la construction d'un pas-à-pas, le moteur doit afficher le nombre de pixels
  d'encre du personnage qu'aucune étape ne dessine.
  (source : docs/cadrage/03-pitch.md §3, portail P1(a) ; docs/cadrage/test-aveugle-itachi/outils/verifier.py ;
  compté sur ce que les étapes dessinent vraiment, aplats compris, dans B1 : conversation 2026-11-30)
- **REQ-15** Si une ligne de séparation compte moins de deux points, alors le moteur doit refuser
  l'analyse avec un message qui nomme cette ligne. (source : conversation 2026-11-30)
- **REQ-16** La description du format d'analyse livrée avec le moteur doit décrire les lignes de
  séparation.
  (source : docs/cadrage/03-pitch.md §3 « Ce qu'on réutilise tel quel » ; docs/cadrage/test-aveugle-itachi/README.md, l'IA a dû « s'écrire ses propres scripts »)
- **REQ-17** Le moteur doit dessiner chaque pixel d'encre du personnage dans au moins une étape, quelle
  que soit la taille du morceau d'aplat auquel il appartient.
  (source : docs/cadrage/03-pitch.md §3 « Le principe », « les étapes couvrent 100 % de l'encre » ; portail P1(a) ;
  dans B1 : conversation 2026-11-30)
- **REQ-18** Si une ligne de séparation traverse un aplat sans le couper en morceaux disjoints, alors le
  moteur doit laisser cet aplat entier. (source : conversation 2026-11-30)

## Fausse porte (C1)

- **REQ-20** La fausse porte doit montrer la promesse, l'exemple noté, le prix de 9,99 € et le bouton
  « Commander ».
  (source : docs/cadrage/03-pitch.md §3 « La fausse porte » ; l'exemple noté se montre par un extrait de
  son pas-à-pas et sa note : conversation 2026-11-30)
- **REQ-21** Quand un visiteur clique sur « Commander », la fausse porte doit afficher l'aveu « Ce
  n'est pas encore ouvert, et rien ne vous sera demandé. » avant le formulaire.
  (source : docs/cadrage/03-pitch.md §3 « La fausse porte »)
- **REQ-22** La fausse porte ne doit demander aucune donnée de paiement.
  (source : docs/cadrage/03-pitch.md §5 no-go 1 ; §4 piège 4, « aucun faux paiement »)
- **REQ-23** Le formulaire doit demander l'e-mail, la case voulue, le prix accepté, l'abonnement
  payant à une IA (Claude, ChatGPT ou aucun) et « D'où venez-vous ? ».
  (source : docs/cadrage/03-pitch.md §3, portail P4 ; docs/cadrage/02-recherche.md R10 §4)
- **REQ-24** Le formulaire doit proposer, sans l'imposer, d'accepter un échange de 20 minutes.
  (source : docs/cadrage/02-recherche.md R10 §4 ; docs/cadrage/03-pitch.md §2 C3)
- **REQ-25** Si le visiteur envoie le formulaire sans cocher le consentement, alors le formulaire doit
  refuser l'envoi.
  (source : docs/cadrage/03-pitch.md §3 « RGPD », « un consentement explicite »)
- **REQ-26** Si le visiteur envoie le formulaire sans l'une des précisions, alors le formulaire doit
  refuser l'envoi en nommant le champ manquant. (source : conversation 2026-11-30 ; niveau « e-mail avec
  précisions » de docs/cadrage/02-recherche.md R10 §4)
- **REQ-27** Quand un visiteur arrive par un lien de suivi, la fausse porte doit joindre le canal de ce
  lien à son inscription. (source : conversation 2026-11-30 ; le numérateur de P4 compte les inscriptions venues des communautés, docs/cadrage/03-pitch.md §3)
- **REQ-28** La fausse porte doit transmettre chaque visite à la mesure d'audience avec le canal du
  lien de suivi.
  (source : docs/cadrage/03-pitch.md §3, P4, « les visites venues des liens de suivi des communautés de dessin (GoatCounter) »)
- **REQ-29** La mention RGPD doit nommer le service de formulaire et le lieu où il héberge les réponses.
  (source : docs/cadrage/03-pitch.md §3 « La fausse porte »)
- **REQ-30** La mention RGPD doit annoncer que les réponses servent seulement à prévenir de
  l'ouverture et à proposer un échange.
  (source : docs/cadrage/03-pitch.md §3 « RGPD », « un but limité »)
- **REQ-31** La mention RGPD doit annoncer que les e-mails seront supprimés au plus tard le 30 juin 2027.
  (source : docs/cadrage/03-pitch.md §3 « RGPD », « au plus tard 6 mois après le bilan » ; date fixe,
  valable pour tout bilan après le 31 décembre 2026 : conversation 2026-11-30)
- **REQ-32** La fausse porte doit créditer l'exemple à David Revoy, sous licence CC BY 4.0, avec un lien
  vers l'œuvre d'origine, en précisant que l'auteur n'est pas associé au projet.
  (source : docs/cadrage/03-pitch.md §3 « L'exemple public » ; docs/cadrage/02-recherche.md R10 §6 ; crédit
  sans titre de série : conversation 2026-11-30)
- **REQ-33** La fausse porte ne doit contenir aucune case protégée, aucune page tirée d'une case protégée ni aucun nom de série dans son texte. Le seul dessin figuratif de la page est l'exemple ; des formes graphiques non figuratives (guides, grille, cadre et tiers, marques de coupe, gouttières, repères lettrés, coches) peuvent l'accompagner.
  (source : docs/cadrage/03-pitch.md §3, « aucun nom de série », lu strictement : conversation 2026-11-30)
  Assouplissement : décision de Grégory du 2026-12-02 (brief Impeccable, docs/plan/proposals/2026-12-02/teaser/brief.md).
- **REQ-34** Quand le service de formulaire accepte une inscription, la fausse porte doit confirmer
  l'inscription au visiteur. (source : conversation 2026-11-30)
- **REQ-35** Si le service de formulaire refuse l'inscription ou ne répond pas dans les 10 s, alors la
  fausse porte doit dire au visiteur que l'inscription a échoué. (source : conversation 2026-11-30)
- **REQ-36** La fausse porte ne doit déposer aucun cookie.
  (source : docs/cadrage/03-pitch.md §3 « RGPD », « la mesure d'audience se fait sans cookie »)
- **REQ-37** Quand un visiteur arrive sans lien de suivi, la fausse porte doit joindre le canal
  « direct » à son inscription. (source : conversation 2026-11-30)
- **REQ-38** La fausse porte doit être rédigée en français seulement : texte, aveu, formulaire, mention
  RGPD, messages de confirmation et d'échec. (source : conversation 2026-11-30)
- **REQ-39** Le formulaire doit demander le prix accepté comme un nombre libre, en euros, sans liste de
  choix. (source : conversation 2026-11-30)

## Stabilité d'une analyse (B5)

- **REQ-40** Quand Grégory lance le script de stabilité sur deux dossiers d'analyse de la même case,
  le script de stabilité doit apparier leurs repères un à un en maximisant le nombre de paires à moins
  de 0,5 cm, puis, à nombre égal, en minimisant la somme des distances. (source : conversation
  2026-11-30)
- **REQ-41** Le script de stabilité doit mesurer la distance de chaque paire en cm, à la moyenne des
  échelles des deux analyses. (source : conversation 2026-11-30)
- **REQ-42** Le script de stabilité doit afficher la part des paires distantes de moins de 0,5 cm.
  (source : docs/cadrage/03-pitch.md §3, P1(c), « au moins 80 % des repères communs à moins de 0,5 cm » ;
  division par les paires, P1 inchangé : conversation 2026-11-30)
- **REQ-43** Le script de stabilité doit conclure « stable » quand cette part atteint au moins 80 %, et
  « instable » sinon.
  (source : docs/cadrage/03-pitch.md §3, P1(c))
- **REQ-44** Le script de stabilité doit lister les repères restés sans paire. (source : conversation 2026-11-30)
- **REQ-45** Si les deux dossiers d'analyse ne contiennent pas la même case, alors le script
  de stabilité doit s'arrêter avec un message. (source : conversation 2026-11-30 ; P1(c) compare « la case 1 relancée »)
- **REQ-46** Si les cadres des deux analyses diffèrent, alors le script de stabilité doit afficher les
  deux cadres. (source : conversation 2026-11-30)
- **REQ-47** Si une analyse ne contient aucun repère, alors le script de stabilité doit s'arrêter avec
  un message qui nomme ce dossier d'analyse. (source : conversation 2026-11-30)
