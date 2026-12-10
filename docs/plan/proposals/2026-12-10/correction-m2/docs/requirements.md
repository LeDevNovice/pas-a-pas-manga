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

---

# Appétit 2 — vendre le pas-à-pas d'une case (proposé le 2026-12-02)

**Périmètre** : tout l'appétit 2 du pitch v2 (`cadrage/appetit-2/03-pitch.md`) : les mesures M1
(recomposition), M2 (fidélité entière), M3 (coût sur l'API), puis le service et sa conformité (source :
conversation 2026-12-02). Les cas d'acceptation sont dans `specs/product.md` §4, à partir de CA-50.

Abréviations des sources : `pitch-2` = `docs/cadrage/appetit-2/03-pitch.md` ; `probleme-2` =
`docs/cadrage/appetit-2/01-probleme.md` ; `recherche-2` = `docs/cadrage/appetit-2/02-recherche.md`.
`(proposed)` = rédigé par l'agent sans source directe, listé dans
`plan/proposals/2026-12-02/appetit-2/questions.md`.

**Repli de M1, appliqué le 2026-12-08.** La porte M1 a échoué sur le temps (`plan/checkpoints/R.md`) :
le service livre l'encre (source : pitch-2 §3 « Les portes », no-go 1 ; ADR-0014). Les règles marquées
**[recomposition]**, REQ-59 et REQ-82 sont **retirées** : leur texte reste ci-dessous, pour la trace des
lignes faites qui les citent (M3.9, M3.10), mais plus rien ne les met en œuvre. Elles sont remplacées par
REQ-137 à REQ-143 (« Images d'étape composées par le service »), sans réutiliser leurs identifiants.

## Recomposition dans le navigateur (M1)

- **REQ-50** [recomposition] [retirée le 2026-12-08, repli de M1, ADR-0014] Quand la page livrée reçoit une analyse et la case qui lui correspond, la page
  livrée doit composer chaque étape avec la même image, au pixel près, que le moteur.
  (source : pitch-2 §3 calendrier, M1 « écrans identiques au pixel près » ; probleme-2 « Décisions »)
- **REQ-51** [recomposition] [retirée le 2026-12-08, repli de M1, ADR-0014] La page livrée doit composer l'encre des étapes à partir de la case gardée par
  l'acheteur, sans recevoir du service aucune image de la case.
  (source : pitch-2 §3 « Le principe », points 1 et 2 ; recherche-2, dernière section)
- **REQ-52** [recomposition] [retirée le 2026-12-08, repli de M1, ADR-0014] La page livrée doit composer le pas-à-pas d'une case de 4 000 px de large en
  30 s au plus sur le téléphone de référence.
  (source : pitch-2 §3 « Les portes », M1 « ≤ 30 s sur un téléphone moyen [hypothèse : seuil] » ; §6 A4,
  « image de 4000 px » ; téléphone de référence : vivo Y33s, conversation 2026-12-05)
- **REQ-53** La page livrée doit afficher une étape par écran.
  (source : recherche-2, « Recommandation (avis) » de la première section, « une étape par écran »)
- **REQ-54** La page livrée doit permettre d'imprimer le pas-à-pas depuis le navigateur.
  (source : pitch-2 §3 « Le principe », point 2)
- **REQ-55** [recomposition] [retirée le 2026-12-08, repli de M1, ADR-0014] Si la case de la commande n'est pas sur l'appareil, alors la page livrée doit
  demander à l'acheteur de redonner sa case.
  (source : pitch-2 §3 « Le principe », point 3)
- **REQ-56** [recomposition] [retirée le 2026-12-08, repli de M1, ADR-0014] Quand l'acheteur redonne une case, la page livrée doit la ramener aux
  dimensions de la case analysée avant de comparer leurs empreintes.
  (source : pitch-2 §3 « Le principe », point 3 ; §4 piège 6)
- **REQ-57** [recomposition] [retirée le 2026-12-08, repli de M1, ADR-0014] Si l'empreinte de la case redonnée s'écarte de l'empreinte de la commande de
  plus que le seuil d'empreinte, alors la page livrée doit refuser de composer le pas-à-pas.
  (source : pitch-2 §3 « Le principe », point 3 ; seuil : (proposed), question Q6)
- **REQ-58** [recomposition] [retirée le 2026-12-08, repli de M1, ADR-0014] Quand la page livrée refuse une case redonnée, elle doit proposer à l'acheteur
  de demander le remboursement par e-mail.
  (source : pitch-2 §3 « Le principe », point 3, « propose le remboursement par e-mail »)
- **REQ-59** [retirée le 2026-12-08, repli de M1, ADR-0014] La commande doit porter l'empreinte de la case analysée.
  (source : pitch-2 §3 « Le principe », point 3 ; la comparaison a besoin d'une référence : (proposed))

## Fidélité entière (M2)

- **REQ-60** Le moteur doit dessiner chaque pixel d'encre de la case situé dans le cadre dans au moins une
  étape.
  (source : pitch-2 §1 « Ce qui change » ; §3 « Les portes », M2 « 100 % de l'encre » ; probleme-2
  « Fidélité entière, périmètre ». Étend REQ-17 du personnage à toute la case)
- **REQ-61** À la fin de la construction d'un pas-à-pas, le moteur doit afficher le nombre de pixels d'encre
  de la case, dans le cadre, qu'aucune étape ne dessine.
  (source : pitch-2 §3 « L'offre », contrôle automatique « 100 % de l'encre couverte ». Étend REQ-14)
- **REQ-62** Le moteur doit dessiner chaque élément que déclare l'analyse dans au moins une étape qui nomme
  cet élément.
  (source : probleme-2 « Fidélité entière, périmètre » : autres personnages, bulles, texte, onomatopées,
  décor, trames, effets ; une étape qui le nomme : (proposed))
- **REQ-63** Le moteur doit placer les étapes des éléments dans l'ordre que déclare l'analyse ; si un
  élément déclaré manque à cet ordre, le moteur doit refuser l'analyse.
  (source : pitch-2 §3 « Le principe », l'IA produit « l'ordre des étapes » ; pour les éléments : décision
  Q7, Grégory, 2026-12-08)
- **REQ-64** Si une analyse qui déclare des éléments contient un champ absent du format d'analyse, ou une
  chaîne qui commence par `data:`, alors le moteur doit refuser l'analyse. (C'est ainsi qu'un masque au
  pixel ou une image est refusé.)
  (source : recherche-2, dernière section : « il faut alors que les zones restent grossières. Un masque au
  pixel près du trait serait l'encre elle-même sous un autre nom » ; aucune limite chiffrée des polygones : décision Q8, Grégory,
  2026-12-08, technical.md §4.7)
- **REQ-144** Si une chaîne d'une analyse contient une balise HTML autre que `p`, `ul`, `li` et `b`, ou une
  balise qui porte un attribut, alors le moteur doit refuser l'analyse avec un message qui nomme la balise
  ou l'attribut. (C'est ainsi qu'une image, un lien ou un script glissé dans un texte est refusé.)
  (source : `SCHEMA.md`, « du HTML simple (`<ul><li>`, `<b>`, `<p>`) » ; les analyses d'Itachi et
  d'exemple n'emploient que `ul`, `li` et `b`, sans attribut ; décision de l'agent, déléguée par Grégory le
  2026-12-10, `docs/plan/proposals/2026-12-10/textes-html/plan.md`)
- **REQ-65** Le prétraitement doit remettre à la boucle d'analyse, avant son premier tour, les bulles, le
  masque du texte, les trames et les composantes de la case.
  (source : recherche-2, « Ce que les chiffres du projet ne disent pas encore » ; pitch-2 §3 calendrier,
  M2 « prétraitement Python »)
- **REQ-145** Le moteur doit compter comme pixel d'encre tout pixel de la case plus sombre que 128, ou plus
  sombre de plus de 40 niveaux que le fond local du papier.
  (source : porte M2 échouée, `docs/plan/checkpoints/V.md` réserve 1 : traits clairs et texte gris perdus
  sur case-3 et case-4 ; mesures du 2026-12-10 ; décision de l'agent, déléguée par Grégory le 2026-12-10, `docs/plan/proposals/2026-12-10/correction-m2/plan.md`)
- **REQ-146** Quand une étape montre l'encre sur la feuille ou dans le zoom, le moteur doit peindre chaque
  pixel dessiné avec la noirceur du modèle à ce pixel, et laisser blanc tout pixel qu'aucune étape n'a
  dessiné.
  (source : V.md §4, « des traits sur des formes pixelisées, pas de vrais coups de crayon » (Grégory,
  M4.9) ; décision de l'agent, déléguée par Grégory le 2026-12-10, `docs/plan/proposals/2026-12-10/correction-m2/plan.md`)
- **REQ-147** Si un élément déclare des parties, alors le moteur doit dessiner son croquis en une étape par
  partie, à la place de chaque partie dans l'ordre déclaré ; si une partie d'un élément manque à cet ordre,
  ou si l'ordre nomme un élément qui a des parties, le moteur doit refuser l'analyse.
  (source : V.md réserve 2, « Sasuke : une seule étape, beaucoup trop grosse » ; 04-grille.md §3.4, une
  partie trop grosse pour un geste de quelques minutes est fausse ; décision de l'agent, déléguée par Grégory le 2026-12-10, `docs/plan/proposals/2026-12-10/correction-m2/plan.md`)
- **REQ-148** Le moteur doit repasser le trait et remplir les aplats de chaque élément dans une étape qui
  nomme cet élément, après les aplats du personnage principal et dans l'ordre déclaré ; un élément qui
  n'a ni trait ni aplat hors de ses hachures n'a pas cette étape.
  (source : V.md réserve 2, « le reste de la case » trop chargé ; texte noirci en partie au croquis (Goku) ;
  décision de l'agent, déléguée par Grégory le 2026-12-10, `docs/plan/proposals/2026-12-10/correction-m2/plan.md`)
- **REQ-149** Si un élément, ou une partie d'élément, ne donne ni `outil` ni `texte`, alors le moteur doit
  afficher l'outil et la consigne par défaut de son type (technical.md §4.7).
  (source : V.md réserve 2, « points de trame et traits de pluie : pas clair pour un amateur », « la
  bulle : aucune indication d'aide » ; décision de l'agent, déléguée par Grégory le 2026-12-10, `docs/plan/proposals/2026-12-10/correction-m2/plan.md`)

## Boucle d'analyse et coût (M3)

- **REQ-70** La boucle d'analyse doit envoyer la case au modèle une seule fois, dans sa première requête.
  (source : recherche-2, « Le cache coupe 70 à 85 % », recommandation : « l'image est envoyée une seule
  fois, en ligne »)
- **REQ-71** La boucle d'analyse doit enregistrer, pour chaque tour, les tokens d'entrée, d'écriture de
  cache, de lecture de cache et de sortie.
  (source : pitch-2 §3 calendrier, M3 « coût mesuré tour par tour » ; recherche-2, mesure 1)
- **REQ-72** À la fin d'une analyse, la boucle d'analyse doit afficher son coût en dollars US, valorisé par
  la table des tarifs. (source : pitch-2 §3 « Les portes », M3)
- **REQ-73** Quand Grégory lance le script de coût sur plusieurs analyses de la boucle, le script de coût
  doit afficher la médiane de leurs coûts.
  (source : pitch-2 §3 « Les portes », M3 « médiane ≤ 4,5 $ sur 5 cases ». Étend REQ-08 aux analyses de la
  boucle)
- **REQ-74** Si une analyse atteint le plafond d'analyse, alors la boucle d'analyse doit s'arrêter et
  marquer l'analyse « échouée : plafond ».
  (source : pitch-2 §3 « L'offre », plafond de coût par analyse ; valeurs : question Q4)
- **REQ-75** Si le modèle refuse une requête, alors la boucle d'analyse doit s'arrêter, sans renvoyer de
  requête, et marquer l'analyse « échouée : refus ».
  (source : pitch-2 §3 « L'offre », « jamais de reformulation pour contourner un refus » ; recherche-2,
  « on ne reformule jamais la demande » ; pas de repli vers un autre modèle : (proposed), question Q3)
- **REQ-76** Si une analyse dure plus que le délai d'analyse, alors la boucle d'analyse doit s'arrêter et
  marquer l'analyse « échouée : délai ».
  (source : pitch-2 §3 « L'offre », « un délai dépassé : remboursé » ; valeur : question Q4)

## Page de vente et commande

- **REQ-80** La page de vente doit montrer la promesse, l'exemple complet, le prix de 9,99 € et le bouton
  « Commander ».
  (source : pitch-2 §3 « Le parcours de l'acheteur », étape 1 ; « L'offre », exemple Pepper&Carrot complet)
- **REQ-81** La page de vente ne doit contenir aucune case protégée ni aucun nom de série.
  (source : pitch-2 §5 no-go 6 ; recherche-2, conformité, « aucun nom de série ni aucune case protégée »)
- **REQ-82** [retirée le 2026-12-08, repli de M1, ADR-0014] Quand l'acheteur choisit sa case, la page de commande doit garder la case sur son appareil.
  (source : pitch-2 §3 « Le parcours de l'acheteur », étape 2)
- **REQ-83** Si le fichier choisi n'est pas une image JPEG ou PNG lisible, alors la page de commande doit le
  refuser avant le paiement.
  (source : probleme-2 « Parcours principal », étape 2, erreurs ; formats : (proposed), question Q9)
- **REQ-84** La page de commande doit demander à l'acheteur d'attester que sa case vient d'une source
  licite. (source : pitch-2 §3 parcours, étape 2 ; recherche-2, conformité)
- **REQ-85** La page de commande doit demander à l'acheteur d'attester un usage privé.
  (source : pitch-2 §3 parcours, étape 2 ; recherche-2, conformité)
- **REQ-86** La page de commande doit demander à l'acheteur d'attester qu'il est majeur.
  (source : pitch-2 §2 « Public » et §3 parcours, étape 2)
- **REQ-87** La page de commande doit présenter, non cochée, la case d'exécution immédiate et de renoncement
  au droit de rétractation.
  (source : pitch-2 §3 parcours, étape 3 ; recherche-2, conformité, L221-28 13°)
- **REQ-88** Si une attestation ou la case de renoncement n'est pas cochée, alors la page de commande doit
  refuser de passer au paiement.
  (source : recherche-2, conformité, « accord exprès et renoncement exprès » ; blocage : (proposed))
- **REQ-89** La page de commande doit faire accepter les CGV avant le paiement.
  (source : recherche-2, conformité, « les CGV et les mentions légales » ; acceptation avant paiement :
  (proposed))
- **REQ-90** Le service doit encaisser 9,99 € pour chaque commande, quelle que soit la case.
  (source : pitch-2 §3 « L'offre », « prix unique » ; §5 no-go 3)
- **REQ-91** Quand le paiement d'une commande est confirmé, le service doit lancer son analyse.
  (source : pitch-2 §3 parcours, étape 4)
- **REQ-92** Si le paiement d'une commande n'est pas confirmé avant l'expiration de sa session de paiement,
  alors le service doit supprimer la case reçue sans lancer d'analyse.
  (source : (proposed), découle de l'envoi de la case avant le paiement, question Q2)
- **REQ-93** Le service ne doit demander aucune donnée sur un enfant.
  (source : pitch-2 §2 « Public », « aucune donnée d'enfant »)
- **REQ-94** Les e-mails du service ne doivent contenir aucun nom de série.
  (source : pitch-2 §5 no-go 6, « les messages » ; recherche-2, conformité)

## Contrôle, relecture et remboursement

- **REQ-100** Quand une analyse se termine, le service doit vérifier qu'elle respecte le format d'analyse.
  (source : pitch-2 §3 « L'offre », contrôle automatique, « schéma d'analyse valide »)
- **REQ-101** Quand une analyse respecte le format d'analyse, le service doit vérifier avec le moteur
  qu'aucun pixel d'encre de la case, dans le cadre, n'est laissé non dessiné.
  (source : pitch-2 §3 « L'offre », contrôle automatique, « 100 % de l'encre couverte »)
- **REQ-102** Quand une analyse respecte le format d'analyse, le service doit vérifier avec le moteur
  qu'aucune étape ne dessine un pixel qui n'est pas de l'encre.
  (source : pitch-2 §3 « L'offre », contrôle automatique, « 0 pixel ajouté »)
- **REQ-103** Si le contrôle automatique d'une commande échoue, alors le service doit rembourser la
  commande. (source : pitch-2 §3 « L'offre », « un échec […] : remboursé »)
- **REQ-104** Si l'analyse d'une commande échoue, alors le service doit rembourser la commande.
  (source : pitch-2 §3 « L'offre », « un refus du modèle ou un délai dépassé : remboursé » ; plafond :
  « une analyse qui l'atteint s'arrête et la commande est remboursée »)
- **REQ-105** Si une commande n'est ni livrée ni remboursée 24 h après la confirmation de son paiement,
  alors le service doit la rembourser.
  (source : pitch-2 §3 « L'offre », livraison « au plus 24 h » et « un délai dépassé : remboursé » ;
  remboursement automatique à 24 h : (proposed))
- **REQ-106** Tant que moins de 20 commandes ont été relues, le service doit mettre en relecture chaque
  commande qui passe le contrôle automatique, au lieu de la livrer.
  (source : pitch-2 §3 « L'offre », « les 20 premières commandes sont relues par Grégory avant d'être
  livrées » ; compte des commandes relues : (proposed))
- **REQ-107** Quand une commande passe en relecture, le service doit envoyer à Grégory un e-mail
  « commande à relire ». (source : (proposed), question Q20)
- **REQ-108** Quand Grégory lance la commande de relecture « livrer » sur une commande en relecture, le
  service doit livrer la commande. (source : conversation 2026-12-02, relecture par commande locale)
- **REQ-109** Quand Grégory lance la commande de relecture « rembourser » sur une commande en relecture, le
  service doit rembourser la commande. (source : conversation 2026-12-02)
- **REQ-110** Quand une commande sort de l'analyse sans passer en relecture, le service doit supprimer sa
  case.
  (source : recherche-2, conformité, « la suppression automatique de l'image dès l'analyse terminée » ;
  pitch-2 §3 « Le principe », point 1, « l'oublie »)
- **REQ-111** Quand une commande en relecture est livrée ou remboursée, le service doit supprimer sa case.
  (source : conversation 2026-12-02, l'image est gardée jusqu'à la relecture, 24 h au plus après le
  paiement, REQ-105)
- **REQ-112** Si le service redémarre, alors il doit rembourser chaque commande en analyse ou en relecture
  dont la case a disparu.
  (source : (proposed), conséquence de la case gardée seulement en mémoire, ADR-0010, question Q19)

## Livraison, suivi et conservation

- **REQ-120** Quand le paiement d'une commande est confirmé, le service doit envoyer à l'acheteur un e-mail
  de confirmation qui contient le lien de la commande.
  (source : pitch-2 §3 parcours, étape 4, « e-mail de confirmation (support durable) avec le lien »)
- **REQ-121** L'e-mail de confirmation doit reprendre l'accord d'exécution immédiate et le renoncement au
  droit de rétractation.
  (source : recherche-2, conformité, « reprise dans l'e-mail de confirmation » ; L221-28 13°)
- **REQ-122** Quand une commande est livrée, le service doit envoyer à l'acheteur un e-mail qui annonce que
  son pas-à-pas est prêt. (source : (proposed), question Q10)
- **REQ-123** Quand une commande est remboursée, le service doit envoyer à l'acheteur un e-mail qui donne
  la raison du remboursement.
  (source : recherche-2, « un refus est affiché comme un résultat (« cette case n'a pas pu être
  analysée ») » ; e-mail : (proposed))
- **REQ-124** Tant qu'une commande n'est pas livrée, la page livrée doit afficher l'état de la commande.
  (source : pitch-2 §3 parcours, étape 4, « écran d'avancement »)
- **REQ-125** Si un lien de commande ne correspond à aucune commande, alors la page livrée doit dire que le
  lien est inconnu, sans autre information. (source : (proposed))
- **REQ-126** Le service doit supprimer l'analyse d'une commande livrée deux ans après sa livraison.
  (source : conversation 2026-12-02, durée déléguée à l'agent ; deux ans : (proposed) après recherche,
  question Q1 ; garantie légale de
  conformité de deux ans pour un contenu numérique fourni en une fois, ordonnance n° 2021-1247,
  C. consom. L224-25-12 s. ; CNIL, comptes inactifs d'achat de contenus numériques, deux ans ; voir
  questions.md Q1)
- **REQ-127** Quand le service supprime l'analyse d'une commande, il doit supprimer l'e-mail de l'acheteur
  de cette commande. (source : conversation 2026-12-02 ; même recherche ; pièces comptables à part, voir
  `specs/technical.md` §6)
- **REQ-128** Si l'analyse d'une commande a été supprimée, alors la page livrée doit dire que le pas-à-pas
  n'est plus disponible. (source : (proposed))

## Images d'étape composées par le service (repli de M1, 2026-12-08)

Source commune : `plan/checkpoints/R.md` §7, décisions de Grégory du 2026-12-08 ; ADR-0014.

- **REQ-137** Quand le service contrôle une analyse avec le moteur, il doit garder les images d'étape que
  le moteur compose à partir de la case, avant de supprimer la case.
  (source : pitch-2 §3 « Les portes », repli de M1 « encre livrée par le serveur » ; ADR-0014, point 1)
- **REQ-138** Quand une commande est livrée, la page livrée doit afficher les images d'étape de cette
  commande. (source : ADR-0014, point 2)
- **REQ-139** Le service ne doit servir les images d'étape d'une commande que sous le lien de cette
  commande. (source : ADR-0014, point 2 ; les images contiennent l'encre de la case)
- **REQ-140** Le service doit supprimer les images d'étape d'une commande 30 jours après sa livraison.
  (source : R.md §7, décision 3 ; ADR-0014, point 3)
- **REQ-141** Quand une commande est remboursée, le service doit supprimer ses images d'étape.
  (source : ADR-0014, point 3 ; une commande en relecture a déjà ses images, REQ-137)
- **REQ-142** Si les images d'étape d'une commande livrée ont été supprimées, alors la page livrée doit
  dire que les images ne sont plus disponibles depuis leur date de suppression.
  (source : ADR-0014, point 3 ; (proposed))
- **REQ-143** La page livrée, l'e-mail « prêt » et la politique de confidentialité doivent donner la durée
  de 30 jours après laquelle les images d'étape sont supprimées ; la page livrée et l'e-mail en donnent
  la date. (source : ADR-0014, point 3 ; R.md §7, décision 3)

## Conformité

- **REQ-130** La page de vente doit donner accès aux mentions légales, aux CGV et à la politique de
  confidentialité. (source : recherche-2, conformité)
- **REQ-131** La politique de confidentialité doit nommer Anthropic comme sous-traitant, aux États-Unis,
  sous clauses contractuelles types. (source : recherche-2, conformité ; pitch-2 §3 calendrier, S5-6)
- **REQ-132** La page de vente et la page livrée doivent porter la fonction « Se rétracter du contrat ici ».
  (source : recherche-2, « depuis le 19 juin 2026, une fonction de rétractation en ligne […] est
  obligatoire » ; sur ces deux pages : (proposed), question Q11)
- **REQ-133** Quand l'acheteur envoie sa rétractation par cette fonction, le service doit lui envoyer un
  accusé de réception par e-mail.
  (source : (proposed), lecture de la directive (UE) 2023/2673 à vérifier, question Q11)
- **REQ-134** La page livrée doit afficher la mention « Réalisé avec l'aide d'une IA (Anthropic Claude) ».
  (source : recherche-2, conformité ; pitch-2 §3 calendrier, S5-6, « mention IA »)
- **REQ-135** La page livrée doit porter une métadonnée lisible par machine qui la signale comme produite
  avec l'aide d'une IA.
  (source : recherche-2, AI Act art. 50 ; pitch-2 §3 calendrier, S5-6 ; format : question Q12)
- **REQ-136** La page de vente doit donner l'adresse de retrait.
  (source : recherche-2, conformité, « une adresse de retrait avec réponse sous 48 h »)
