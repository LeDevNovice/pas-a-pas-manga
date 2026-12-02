# Spécification produit — appétit 1 (preuve), lots A4, B1, C1, B5

> Brouillon proposé le 2026-11-30 à partir de `docs/cadrage/` (pitch v4.2). Comportement seulement :
> ni pile technique ni noms de fichiers. Chaque choix porte sa source : `(source : …)`. Tranché avec
> Grégory le 2026-11-30.

## 1. Problème et personnes

**Le problème du produit** (source : docs/cadrage/03-pitch.md §1) : des amateurs qui aiment reproduire
des dessins de manga qu'ils choisissent eux-mêmes, sans connaître les méthodes de construction,
recopient directement les traits définitifs ; une erreur de proportion ou de placement ne se voit
qu'en cours de route, et le dessin finit abandonné.

**Ce que fait l'appétit 1** (source : docs/cadrage/03-pitch.md §2) : une preuve à coût nul de 6
semaines, qui ne vend rien. À la fin existent les chiffres des cinq portails et une décision écrite.
Ce brouillon couvre quatre de ses lots, qui fournissent des mesures à trois portails :

| Lot | Qui s'en sert | Ce qui change pour lui | Portail servi |
|---|---|---|---|
| A4 — script de coût | Grégory | Il connaît le coût estimé de chaque analyse sans rien payer | P2 (coût) |
| B1 — lignes de séparation | L'IA qui analyse, puis Grégory | L'IA sépare deux parties d'un même aplat noir sans bricoler ses propres scripts | P1 (qualité), P2 (coût) |
| C1 — fausse porte | Les visiteurs venus des communautés de dessin, puis Grégory | Le visiteur voit l'offre, apprend tout de suite qu'elle n'est pas ouverte et peut s'inscrire ; Grégory compte visites et inscriptions par canal | P4 (demande) |
| B5 — script de stabilité | Grégory | Il sait si deux analyses de la même case posent les repères aux mêmes endroits | P1(c) (stabilité) |

(source : docs/cadrage/03-pitch.md §2 A4, B1, B5, C1 ; pour B1 et le coût, docs/cadrage/02-recherche.md R7,
« un moteur qui gère les lignes de séparation dans les aplats » comme piste pour baisser le coût)

## 2. Règles

Les règles numérotées sont dans `../requirements.md` :

- **Coût d'une analyse** : REQ-01 à REQ-09.
- **Lignes de séparation** : REQ-10 à REQ-18.
- **Fausse porte** : REQ-20 à REQ-39.
- **Stabilité** : REQ-40 à REQ-47.

Règles de conduite qui ne sont pas des comportements logiciels, rappelées pour mémoire :

- Le moteur est **figé** (étiqueté dans le dépôt) à la fin des 5 h de B1, fini ou non, et ce fait est
  noté (source : docs/cadrage/03-pitch.md §2 B1).
- Un refus du modèle n'est jamais contourné par une reformulation (source : docs/cadrage/03-pitch.md §4 piège 7).
- A2 ne retient que des communautés de dessin francophones, puisque la fausse porte est en français
  seulement (source : conversation 2026-11-30).

## 3. Parcours

### 3.1 Mesurer le coût d'une analyse (A4)

1. Grégory lance une analyse dans son Claude Code, depuis le dossier d'analyse de la case
   (source : docs/cadrage/03-pitch.md §3 « Où les analyses tournent »). L'IA peut lancer des sous-agents.
2. L'analyse finie, il lance le script de coût en lui donnant ce dossier d'analyse.
3. Il lit le coût estimé en dollars US, avec la date et la source de la table des tarifs (REQ-01, REQ-05).
4. En semaine 5, il lance le script de coût sur les dossiers d'analyse des cases analysées et lit la
   médiane, qu'il reporte dans P2 (REQ-08 ; source : docs/cadrage/03-pitch.md §3 P2).

Erreurs et cas vides :
- **Aucun journal trouvé** : dossier mal désigné, ou journaux effacés par le nettoyage automatique de
  Claude Code. Le script s'arrête et dit où il a cherché (REQ-07 ; voir `technical.md` §6).
- **Modèle inconnu** : une requête vient d'un modèle absent de la table des tarifs. Le script s'arrête
  au lieu d'afficher un coût faux (REQ-06). Les lignes sans aucun token ne comptent pas (REQ-09).

### 3.2 Séparer deux parties d'un même aplat (B1)

1. L'IA qui analyse lit la description du format d'analyse livrée avec le moteur, qui décrit les lignes
   de séparation (REQ-16).
2. Quand deux parties se partagent un même aplat noir (par exemple les cheveux et le vêtement d'Itachi),
   elle déclare une ligne de séparation, une suite de points posée sur la frontière
   (source : docs/cadrage/test-aveugle-itachi/README.md, « Limites »).
3. Le moteur coupe l'aplat en morceaux d'aplat (REQ-10), donne chaque morceau à sa partie (REQ-11) et
   rattache l'encre située sous la ligne à un morceau voisin (REQ-12).
4. Le moteur construit le pas-à-pas : il dessine toute l'encre du personnage (REQ-17), seulement elle
   (REQ-13), et affiche le nombre de pixels d'encre du personnage qu'aucune étape ne dessine (REQ-14).

Erreurs :
- **Ligne de séparation dégénérée** (moins de deux points) : le moteur refuse l'analyse et nomme la ligne (REQ-15).
- **Ligne qui entame un aplat sans le couper en deux** : l'aplat reste entier (REQ-18).
- **Ligne qui ne touche aucun aplat** : elle ne change rien (REQ-10 ne s'applique qu'aux aplats coupés).

### 3.3 Découvrir l'offre et s'inscrire (C1)

Le texte exact de la page (promesse, libellés, messages de confirmation et d'échec) ira dans
`docs/specs/design.md`, dont l'agent proposera un brouillon à relire et adopter avant C1 (source :
conversation 2026-11-30).

1. Un visiteur suit, depuis une communauté de dessin, le lien de suivi de cette communauté
   (source : docs/cadrage/03-pitch.md §2 C1 et C2). L'audience de Grégory a son propre lien de suivi,
   compté à part (source : docs/cadrage/03-pitch.md §3 P4).
2. La fausse porte montre la promesse, l'exemple noté, le prix de 9,99 € et le bouton « Commander »
   (REQ-20), avec le crédit de l'exemple (REQ-32). Sa visite est transmise avec son canal (REQ-28), sans
   cookie (REQ-36).
3. Il clique sur « Commander » et lit tout de suite l'aveu (REQ-21). Rien ne lui est demandé pour payer (REQ-22).
4. Le formulaire suit : e-mail, case voulue, prix accepté, abonnement payant à une IA, « D'où
   venez-vous ? » (REQ-23), l'échange de 20 minutes en option (REQ-24), la mention RGPD (REQ-29 à
   REQ-31) et la case de consentement.
5. Il envoie. L'inscription part vers le service de formulaire avec le canal du lien suivi (REQ-27), et
   la fausse porte confirme l'inscription (REQ-34).

Erreurs et cas vides :
- **Consentement non coché** : envoi refusé (REQ-25).
- **Précision manquante** : envoi refusé, le champ manquant est nommé (REQ-26).
- **Service de formulaire en panne** : le visiteur apprend que l'inscription a échoué (REQ-35).
- **Visiteur arrivé sans lien de suivi** (lien recopié sans paramètre) : son inscription porte le
  canal « direct » (REQ-37).

### 3.4 Mesurer la stabilité d'une analyse (B5)

1. En semaine 5, Grégory relance l'analyse de la case 1 avec le même moteur figé
   (source : docs/cadrage/03-pitch.md §2 B5), dans un nouveau dossier d'analyse (source : conversation 2026-11-30).
2. Il lance le script de stabilité sur le dossier d'analyse d'origine et sur le nouveau.
3. Le script apparie les repères des deux analyses (REQ-40), mesure chaque paire en cm (REQ-41),
   affiche la part des paires à moins de 0,5 cm (REQ-42), conclut « stable » ou « instable » (REQ-43) et
   liste les repères sans paire (REQ-44).
4. Grégory reporte la conclusion dans P1(c) (source : docs/cadrage/03-pitch.md §3 P1).

Erreurs :
- **Deux cases différentes** : le script s'arrête (REQ-45).
- **Cadres différents** : le script affiche les deux cadres à côté de la conclusion (REQ-46).
- **Analyse sans repère** : le script s'arrête et nomme le dossier d'analyse (REQ-47).

## 4. Cas d'acceptation

Tarifs de référence des cas de coût, ceux de Claude Opus 5.5 (identifiant `claude-opus-5-5`), en
dollars US par million de tokens : entrée 4 ; sortie 20 ; lecture de cache 0,20 ; écriture de cache
à 5 min 5 ; écriture de cache à 1 h 8 (source : https://platform.claude.com/docs/en/about-claude/pricing,
relevé par https://www.cloudzero.com/blog/claude-opus-5-pricing/ le 2026-11-30).

### Coût d'une analyse

- **CA-01** (REQ-01, REQ-04) — **Étant donné** un dossier d'analyse dont le journal contient une
  requête de `claude-opus-5-5` avec 50 000 tokens d'entrée, 100 000 de sortie, 1 000 000 de lecture de
  cache et 200 000 d'écriture de cache à 5 min, **quand** Grégory lance le script de coût sur ce
  dossier, **alors** il lit « 3,40 $ » (0,20 + 2,00 + 0,20 + 1,00).
- **CA-02** (REQ-04) — **Étant donné** une requête de `claude-opus-5-5` dont les 100 000 tokens
  d'écriture de cache sont tous à 1 h, **quand** le script de coût la valorise, **alors** elle coûte
  0,80 $ ; la même requête sur un modèle dont l'écriture de cache à 1 h vaut 4 $ coûte 0,40 $.
- **CA-03** (REQ-03) — **Étant donné** une requête `req_A` enregistrée sur trois lignes du journal avec
  1 000 tokens d'entrée chacune et 8, 8 puis 310 tokens de sortie, **quand** le script de coût lit ce
  journal, **alors** il compte une requête, 1 000 tokens d'entrée et 310 tokens de sortie.
- **CA-04** (REQ-02) — **Étant donné** un dossier d'analyse dont la session principale coûte 1,00 $ et
  dont un sous-agent a coûté 2,00 $, **quand** Grégory lance le script de coût, **alors** il lit « 3,00 $ ».
- **CA-05** (REQ-05) — **Étant donné** une table des tarifs datée du 2026-09-22 qui cite
  `https://platform.claude.com/docs/en/about-claude/pricing`, **quand** le script de coût affiche un
  coût, **alors** il affiche aussi cette date et cette source.
- **CA-06** (REQ-06) — **Étant donné** un journal dont une requête nomme le modèle `claude-inconnu-9`
  avec 10 tokens de sortie, **quand** Grégory lance le script de coût, **alors** le script s'arrête en
  erreur, le message contient `claude-inconnu-9`, et aucun montant n'est affiché.
- **CA-07** (REQ-07) — **Étant donné** le dossier d'analyse `/home/gregory/analyses/case-9` qu'aucun
  journal n'a pour dossier de travail, **quand** Grégory lance le script de coût, **alors** le script
  s'arrête en erreur avec un message qui contient ce chemin et le dossier de journaux parcouru.
- **CA-08** (REQ-08) — **Étant donné** trois dossiers d'analyse estimés à 4,10 $, 5,30 $ et 9,00 $,
  **quand** Grégory lance le script de coût sur les trois, **alors** il lit la médiane « 5,30 $ » ;
  avec quatre dossiers à 4,00 $, 5,00 $, 6,00 $ et 9,00 $, il lit « 5,50 $ ».
- **CA-09** (REQ-09) — **Étant donné** le journal de CA-01 auquel s'ajoute une ligne du modèle
  `<synthetic>` dont tous les compteurs de tokens valent 0, **quand** Grégory lance le script de coût,
  **alors** il lit « 3,40 $ » sans erreur.

### Lignes de séparation

Case de test commune (synthétique, aucune case protégée, source : docs/cadrage/03-pitch.md §5 no-go 3) :
case blanche de 200 × 100 px ; un rectangle noir plein de x = 40 à 159 et y = 30 à 69 (4 800 px) ;
personnage = toute la case ; partie `cheveux` = polygone couvrant x < 110 ; partie `vetement` = polygone
couvrant x ≥ 110 ; ligne de séparation `nuque` de (100, 20) à (100, 80), tracée sur la seule colonne
x = 100 (technical.md §4.1).

- **CA-10** (REQ-10, REQ-12) — **Étant donné** la case de test **sans** ligne de séparation, **quand**
  le moteur calcule les aplats, **alors** il en trouve un ; **avec** la ligne `nuque`, il trouve deux
  morceaux d'aplat : x = 40 à 100 (2 440 px, la colonne x = 100 étant rattachée au plus grand des deux
  morceaux, 60 colonnes contre 59) et x = 101 à 159 (2 360 px).
- **CA-11** (REQ-11) — **Étant donné** la case de test avec la ligne `nuque`, **quand** le moteur
  attribue les morceaux, **alors** le morceau de gauche va à `cheveux` et celui de droite à `vetement`
  (50 de ses colonnes dans `vetement`, 9 dans `cheveux`) ; sans la ligne, l'aplat entier va à `cheveux`
  (70 colonnes contre 50).
- **CA-12** (REQ-12) — **Étant donné** la case de test avec la ligne `nuque`, **quand** le moteur
  attribue les morceaux, **alors** les deux morceaux réunis comptent 4 800 px.
- **CA-13** (REQ-13) — **Étant donné** la case de test avec la ligne `nuque`, **quand** le moteur
  construit le pas-à-pas, **alors** aucune étape ne dessine en trait ou en aplat un pixel blanc de la case.
- **CA-14** (REQ-14) — **Étant donné** la case de test avec la ligne `nuque`, **quand** le moteur
  construit le pas-à-pas, **alors** il affiche « 0 » à la fin de la construction.
- **CA-15** (REQ-15) — **Étant donné** une analyse dont la ligne de séparation `nuque` n'a qu'un point,
  **quand** le moteur la lit, **alors** il la refuse avec un message qui contient `nuque`.
- **CA-16** (REQ-16) — **Étant donné** la description du format d'analyse livrée avec le moteur figé,
  **quand** on la lit, **alors** elle décrit le champ des lignes de séparation, ses coordonnées en
  pixels de la case et un exemple.
- **CA-17** (REQ-17, REQ-14) — **Étant donné** la case de test avec, à la place de `nuque`, une ligne de
  séparation de (41, 20) à (41, 80), qui laisse à gauche un morceau d'aplat de 40 px (colonne x = 40 ;
  la colonne x = 41 va au morceau de droite, le plus grand), **quand** le moteur construit le
  pas-à-pas, **alors** les 40 px de la colonne x = 40 sont dessinés dans une étape et le moteur affiche
  « 0 » (le moteur actuel écarte les morceaux d'aplat de moins de 80 px ; B1 corrige cela, source :
  conversation 2026-11-30).
- **CA-18** (REQ-18) — **Étant donné** la case de test avec, à la place de `nuque`, une ligne de
  séparation de (100, 20) à (100, 50), qui entame le rectangle sans le traverser, **quand** le moteur
  calcule les aplats, **alors** il en trouve un seul de 4 800 px.

### Fausse porte

- **CA-20** (REQ-20) — **Étant donné** un visiteur qui ouvre la fausse porte, **quand** la page est
  chargée, **alors** il voit la promesse, quelques étapes du pas-à-pas de l'exemple et sa note,
  « 9,99 € » et un bouton « Commander ».
- **CA-21** (REQ-21) — **Étant donné** la fausse porte chargée, formulaire masqué, **quand** le
  visiteur clique sur « Commander », **alors** la phrase « Ce n'est pas encore ouvert, et rien ne vous
  sera demandé. » apparaît, et le formulaire apparaît après elle.
- **CA-22** (REQ-22) — **Étant donné** la fausse porte et son formulaire affichés, **quand** on
  inventorie les champs, **alors** aucun ne demande un numéro de carte, un IBAN ou un autre moyen de
  paiement, et aucune requête ne part vers un prestataire de paiement.
- **CA-23** (REQ-23) — **Étant donné** le formulaire affiché, **quand** on lit ses champs, **alors** on
  trouve « E-mail », « Case voulue », « Prix accepté », « Abonnement payant à une IA » (choix : Claude,
  ChatGPT, aucun) et « D'où venez-vous ? ».
- **CA-24** (REQ-24) — **Étant donné** le formulaire rempli sans cocher l'échange de 20 minutes,
  consentement coché, **quand** le visiteur l'envoie, **alors** l'inscription part avec « échange : non ».
- **CA-25** (REQ-25) — **Étant donné** le formulaire entièrement rempli, consentement non coché,
  **quand** le visiteur l'envoie, **alors** l'envoi est refusé et aucune requête ne part vers le
  service de formulaire.
- **CA-26** (REQ-26) — **Étant donné** le formulaire rempli sauf « Prix accepté », consentement coché,
  **quand** le visiteur l'envoie, **alors** l'envoi est refusé et le message nomme « Prix accepté ».
- **CA-27** (REQ-27) — **Étant donné** un visiteur arrivé par `…/?campaign=fausse-porte&ref=discord-manga`,
  **quand** il envoie une inscription valide, **alors** l'inscription reçue par le service de
  formulaire porte le canal `discord-manga`.
- **CA-28** (REQ-28) — **Étant donné** un visiteur arrivé par `…/?campaign=fausse-porte&ref=discord-dessin`,
  **quand** la page est chargée, **alors** une visite part vers la mesure d'audience avec l'adresse de
  la page, paramètre `ref=discord-dessin` compris.
- **CA-29** (REQ-29) — **Étant donné** le service de formulaire retenu, Forminit, et le lieu
  d'hébergement confirmé en A2 (Irlande, UE, au relevé du 2026-11-30), **quand** le visiteur lit la
  mention RGPD, **alors** il y lit ce nom et ce lieu.
- **CA-30** (REQ-30) — **Étant donné** la mention RGPD, **quand** le visiteur la lit, **alors** elle dit
  que les réponses servent seulement à prévenir de l'ouverture et à proposer un échange.
- **CA-31** (REQ-31) — **Étant donné** la fausse porte publiée, **quand** le visiteur lit la mention
  RGPD, **alors** elle annonce la suppression des e-mails au plus tard le 30 juin 2027.
- **CA-32** (REQ-32) — **Étant donné** la fausse porte chargée, **quand** le visiteur regarde
  l'exemple, **alors** il lit le nom de David Revoy, un lien vers la licence CC BY 4.0, un lien vers
  l'œuvre d'origine et la précision que l'auteur n'est pas associé au projet.
- **CA-33** (REQ-33) — **Étant donné** la fausse porte publiée, **quand** on inventorie ses dessins et
  son texte visible, **alors** le seul dessin figuratif de la page est l'exemple sous CC BY 4.0 (aucune autre image ;
  des SVG en ligne faits seulement de traits, de formes géométriques et de texte sont permis), et le texte ne
  contient ni « Pepper&Carrot » ni aucun nom de la liste des séries tenue par Grégory (au moins celles
  des cases de la règle de choix et des exemples de `docs/cadrage/00-capture.md`).
- **CA-34** (REQ-34) — **Étant donné** un service de formulaire qui accepte l'envoi, **quand** le
  visiteur envoie une inscription valide, **alors** un message de confirmation remplace le formulaire.
- **CA-35** (REQ-35) — **Étant donné** un service de formulaire qui répond par une erreur, ou ne répond
  pas en 10 s, **quand** le visiteur envoie une inscription valide, **alors** un message dit que
  l'inscription a échoué.
- **CA-36** (REQ-36) — **Étant donné** un visiteur qui charge la page, clique sur « Commander » et envoie
  une inscription valide, **quand** on inspecte le navigateur, **alors** il ne contient aucun cookie.
- **CA-37** (REQ-37) — **Étant donné** un visiteur arrivé sur la page sans paramètre `ref`, **quand** il
  envoie une inscription valide, **alors** l'inscription porte le canal `direct`.
- **CA-38** (REQ-38) — **Étant donné** la fausse porte publiée, **quand** on inspecte la page, **alors**
  sa langue déclarée est le français (`lang="fr"`) et aucun lien ni bouton ne propose une autre langue.
- **CA-39** (REQ-39) — **Étant donné** le formulaire affiché, **quand** le visiteur tape « 7,50 » dans
  « Prix accepté » et envoie une inscription valide, **alors** l'inscription porte un prix accepté de
  7,50 € ; le champ n'offre aucune liste de choix.

### Stabilité

Échelle commune des cas : cadre de x0 = 0, y0 = 0, x1 = 1000, y1 = 600 px pour 25 × 15 cm, soit
40 px/cm ; 0,5 cm = 20 px.

- **CA-40** (REQ-40) — **Étant donné** une analyse 1 aux repères R1 (100, 100), R2 (200, 100),
  R3 (300, 300) et une analyse 2 aux repères S1 (298, 303), S2 (103, 104), S3 (205, 100), **quand**
  Grégory lance le script de stabilité, **alors** les paires sont R1–S2, R2–S3 et R3–S1.
- **CA-41** (REQ-41) — **Étant donné** une analyse 1 à 40 px/cm, une analyse 2 à 50 px/cm et une paire
  distante de 18 px dans la case, **quand** le script mesure la paire, **alors** il affiche 0,40 cm
  (échelle moyenne de 45 px/cm), quel que soit l'ordre des deux dossiers.
- **CA-42** (REQ-42, REQ-43) — **Étant donné** deux analyses de 5 repères dont les paires sont
  distantes de 5, 10, 19, 15 et 30 px, **quand** Grégory lance le script de stabilité, **alors** il lit
  « 80 % » et « stable » ; avec des paires à 5, 10, 20, 15 et 30 px (20 px = 0,5 cm, pas « moins de »),
  il lit « 60 % » et « instable ».
- **CA-43** (REQ-42, REQ-44) — **Étant donné** une analyse 1 de 14 repères et une analyse 2 de 12
  repères dont les 12 paires sont à moins de 20 px, **quand** Grégory lance le script de stabilité,
  **alors** il lit « 100 % » (12 paires sur 12) et « stable », et la liste des 2 repères de l'analyse 1
  restés sans paire, avec leur nom.
- **CA-44** (REQ-45) — **Étant donné** deux dossiers d'analyse dont les fichiers de case diffèrent d'au
  moins un octet, **quand** Grégory lance le script de stabilité, **alors** le script s'arrête en erreur
  avec un message qui dit que les deux dossiers n'analysent pas la même case.
- **CA-45** (REQ-46) — **Étant donné** une analyse 1 au cadre (0, 0, 1000, 600) et une analyse 2 au
  cadre (10, 0, 1000, 600), **quand** Grégory lance le script de stabilité, **alors** il affiche les
  deux cadres à côté de la conclusion.
- **CA-46** (REQ-47) — **Étant donné** une analyse 2 sans repère, dans le dossier d'analyse
  `case-1-relance`, **quand** Grégory lance le script de stabilité, **alors** le script s'arrête en
  erreur avec un message qui contient `case-1-relance`.
- **CA-47** (REQ-40, REQ-42) — **Étant donné** une analyse 1 aux repères A (100, 100) et B (119, 100) et
  une analyse 2 aux repères Y (100, 100) et X (83, 105), **quand** Grégory lance le script de stabilité,
  **alors** les paires sont A–X (17,7 px) et B–Y (19 px), et il lit « 100 % » ; l'appariement de plus
  petite somme (A–Y, B–X à 36,4 px) n'aurait donné que 50 %.

## 5. Hors périmètre

Délibérément absent de ce brouillon :

- **Le service payant et tout l'appétit 2** (source : conversation 2026-11-30 ; docs/cadrage/03-pitch.md §6).
- **Les no-gos de l'appétit 1** (source : docs/cadrage/03-pitch.md §5) : encaisser quoi que ce soit ou
  créer la micro-entreprise ; analyser la case de quelqu'un d'autre ; publier une case protégée ou une
  page tirée d'une case protégée ; clé d'API, nom de domaine, avocat, publicité payante ; page de
  commande réelle, serveur, Stripe ; distribuer le kit ; points posés à la main, images générées,
  mineurs, galerie, plusieurs personnages, trames, couleur.
- **Les autres lots de l'appétit 1**, hors de ce périmètre (source : conversation 2026-11-30) : A1, A2,
  A3 (tâches de Grégory), l'assemblage du dossier d'analyse (première moitié de A4 ; seule la
  description du format, livrée avec le moteur, est ici, REQ-16), B2, B2', B3, B4, C2, C3, D1, D2, le
  bilan et le tableau de décision.
- **Le reste du vérificateur automatique de P1(a)** (chaque repère à moins de 0,2 cm de l'encre, chaque
  position écrite égale à la mesure sur le trait) : il n'apparaît dans aucun lot du pitch. C'est un lot
  à part, spécifié et planifié plus tard, avant la notation de la semaine 4 (B4), sur les heures
  facultatives (source : conversation 2026-11-30). Le décompte des pixels d'encre non dessinés et l'absence de pixel ajouté sont ici
  (REQ-13, REQ-14, REQ-17).
