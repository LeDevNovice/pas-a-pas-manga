# Spécification produit — appétit 1 (preuve) et appétit 2 (vente)

> Appétit 1 : brouillon proposé le 2026-11-30 à partir de `docs/cadrage/` (pitch v4.2), tranché avec
> Grégory le 2026-11-30. Appétit 2 : brouillon proposé le 2026-12-02 à partir de
> `docs/cadrage/appetit-2/` (pitch v2), à relire et adopter (§1.1, §2, §3.5 à §3.10, §4 à partir de
> CA-50, §5.2) ; repli de M1 appliqué le 2026-12-08 (`docs/plan/proposals/2026-12-08/repli-m1/`). Comportement seulement : ni pile technique ni noms de fichiers. Chaque choix porte sa
> source : `(source : …)` ; `(proposed)` renvoie à `docs/plan/proposals/2026-12-02/appetit-2/questions.md`.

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


### 1.1 Appétit 2 — vendre le pas-à-pas d'une case (proposé le 2026-12-02)

**Qui** (source : docs/cadrage/appetit-2/03-pitch.md §1) : des adultes qui aiment reproduire au crayon des
cases de manga qu'ils choisissent, seuls ou avec un enfant, et qui achètent pour eux. Seul un adulte
commande et paie ; aucune donnée d'enfant n'est collectée (source : même document, §2 « Public »).

**Le problème** (même source) : pour un personnage populaire dans une pose type, un tuto gratuit existe et
suffit. Pour **leur** case (une scène, plusieurs personnages, des bulles, un décor), il n'y a pas de tuto :
ils recopient à l'instinct, l'erreur de construction se voit tard, et ils abandonnent.

**Ce que fait l'appétit 2** (même source, §2 et §3) : en 8 semaines, une page de vente ouverte, conforme et
testée ; puis 4 semaines d'observation. La preuve de demande est une commande d'un inconnu.

| Partie | Qui s'en sert | Ce qui change pour lui | Porte |
|---|---|---|---|
| M1 — recomposition | Grégory | Mesurer si le pas-à-pas peut se composer sur l'appareil de l'acheteur. Porte échouée le 2026-12-08 : le service compose les images d'étape (repli) | M1 |
| M2 — fidélité entière | L'acheteur | Toute la case est dessinée : autres personnages, bulles et texte, décor, trames, effets | M2 |
| M3 — boucle d'analyse | Grégory | Il connaît le coût réel d'une analyse sur l'API, tour par tour | M3 |
| Service | L'acheteur, puis Grégory | Il commande, paie 9,99 €, reçoit son pas-à-pas en quelques minutes (24 h au plus) ; Grégory relit les 20 premières commandes | Ouverture |

(source : docs/cadrage/appetit-2/03-pitch.md §3 « Le calendrier » et « Les portes »)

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


Appétit 2 (proposé le 2026-12-02) :

- **Recomposition dans le navigateur (M1)** : REQ-50 à REQ-59 (REQ-53 et REQ-54 seules en vigueur ; les autres retirées le 2026-12-08).
- **Fidélité entière (M2)** : REQ-60 à REQ-65, REQ-144 à REQ-149.
- **Boucle d'analyse et coût (M3)** : REQ-70 à REQ-76.
- **Page de vente et commande** : REQ-80 à REQ-94.
- **Contrôle, relecture et remboursement** : REQ-100 à REQ-112.
- **Livraison, suivi et conservation** : REQ-120 à REQ-128.
- **Images d'étape composées par le service (repli de M1)** : REQ-137 à REQ-143.
- **Conformité** : REQ-130 à REQ-136.

Règles de conduite de l'appétit 2, qui ne sont pas des comportements logiciels :

- Les analyses de M1 et M2 tournent dans le Claude Code de Grégory, sur son abonnement Pro, sur des cases de
  ses propres volumes ; l'API ne sert qu'à M3 et à la recette, environ 8 analyses (source :
  docs/cadrage/appetit-2/03-pitch.md §2 « Où tournent les analyses »).
- Aucune case protégée n'entre dans le dépôt public, même pour M1 et M2 : les tests portent sur des cases
  synthétiques ou sur l'exemple sous CC BY 4.0 (source : technical.md §1.2).
- Pas d'ouverture sans la fidélité entière : si M2 échoue, on corrige le moteur d'abord (source :
  docs/cadrage/appetit-2/03-pitch.md §2 « Exception » et §5 no-go 2).
- Une commande d'un proche ne compte pas comme preuve de demande (source : même document, §2).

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


### 3.5 Rejouer le moteur dans un navigateur (M1)

1. Grégory ouvre la page livrée sur un ordinateur, avec l'analyse d'une case et la case elle-même
   (Itachi, de ses propres volumes, hors du dépôt public) (source : docs/cadrage/appetit-2/03-pitch.md §3
   calendrier, S1).
2. La page compose les étapes sur l'appareil (REQ-51). Grégory compare chaque étape avec celle du moteur :
   elles sont identiques au pixel près (REQ-50).
3. Il refait la même chose sur le téléphone de référence (vivo Y33s) avec une case de 4 000 px de large et relève le
   temps de composition (REQ-52).
4. Il reporte le résultat dans la porte M1. Si elle échoue, le repli décidé d'avance s'applique : l'encre
   est livrée par le service (source : même document, §3 « Les portes »).

Résultat (2026-12-08, `docs/plan/checkpoints/R.md`) : identité tenue, environ 192 s sur le téléphone de
référence ; porte échouée, repli appliqué (ADR-0014).

### 3.6 Dessiner toute la case (M2)

1. Le prétraitement remet à l'analyse les bulles, le masque du texte, les trames et les composantes de la
   case (REQ-65).
2. L'analyse déclare, en plus du personnage, les éléments de la case : autres personnages, bulles, texte,
   onomatopées, décor, trames, effets, chacun en zones grossières (REQ-64), et leur place dans l'ordre des
   étapes (REQ-63) (source : docs/cadrage/appetit-2/01-probleme.md « Fidélité entière, périmètre »).
3. Le moteur dessine chaque élément dans une étape qui le nomme (REQ-62), une étape par partie quand
   l'élément est découpé (REQ-147), puis le repasse et le noircit dans sa propre étape (REQ-148). Il
   dessine toute l'encre de la case dans le cadre (REQ-60), traits clairs compris (REQ-145), sans pixel
   ajouté (REQ-13), avec la noirceur du modèle (REQ-146), et affiche « 0 » à la fin (REQ-61). Une étape
   d'élément sans consigne affiche celle de son type (REQ-149).
4. Grégory note les étapes avec la grille, case par case, sur Itachi complet, Goku avec bulles et deux
   cases nouvelles de ses volumes (source : docs/cadrage/appetit-2/03-pitch.md §3 calendrier, S2-3).

Erreurs : **analyse avec un masque au pixel ou une image** : le moteur la refuse (REQ-64).

### 3.7 Mesurer le coût d'une analyse sur l'API (M3)

1. Grégory lance la boucle d'analyse sur une case. La case part une seule fois, dans la première
   requête (REQ-70).
2. Chaque tour est enregistré avec ses tokens (REQ-71) ; à la fin, la boucle affiche le coût de l'analyse
   (REQ-72).
3. Après 5 cases, il lance le script de coût sur les 5 analyses et lit la médiane (REQ-73), qu'il reporte
   dans la porte M3 (source : docs/cadrage/appetit-2/03-pitch.md §3 « Les portes »).

Erreurs : **plafond atteint** (REQ-74), **refus du modèle** (REQ-75), **délai dépassé** (REQ-76) : la boucle
s'arrête et marque l'analyse échouée. Un refus pendant M3 arrête la mesure : Grégory décide (source :
même document, §3 « Les portes », M3).

### 3.8 Commander et payer (acheteur)

1. L'acheteur arrive sur la page de vente : promesse, exemple complet, 9,99 €, « Commander » (REQ-80),
   sans nom de série ni case protégée (REQ-81) ; mentions légales, CGV, confidentialité (REQ-130), adresse
   de retrait (REQ-136) et fonction « Se rétracter du contrat ici » (REQ-132).
2. Il clique sur « Commander » et choisit sa case.
3. Il atteste source licite (REQ-84), usage privé (REQ-85) et majorité (REQ-86), coche la case non
   pré-cochée d'exécution immédiate et de renoncement (REQ-87) et accepte les CGV (REQ-89).
4. Il paie 9,99 € (REQ-90). Le paiement confirmé lance l'analyse (REQ-91) et l'e-mail de confirmation part
   avec le lien de la commande et le renoncement (REQ-120, REQ-121).

Erreurs et cas vides :
- **Fichier illisible ou d'un autre format** : refusé avant le paiement (REQ-83).
- **Une case non cochée** : pas de paiement (REQ-88).
- **Paiement abandonné ou refusé** : la case reçue est supprimée, rien n'est analysé (REQ-92).

### 3.9 Recevoir et suivre son pas-à-pas (acheteur)

1. L'acheteur ouvre le lien de la commande. Tant que la commande n'est pas livrée, la page livrée montre son
   état (REQ-124).
2. Le service contrôle l'analyse : format (REQ-100), toute l'encre (REQ-101), aucun pixel ajouté (REQ-102) ;
   il garde les images d'étape composées par le moteur, puis supprime la case (REQ-137, REQ-110).
3. La commande est livrée ; l'e-mail « prêt » part avec la date de suppression des images (REQ-122,
   REQ-143). Sur n'importe quel appareil, le lien affiche les images de la commande (REQ-138, REQ-139),
   une étape par écran (REQ-53), imprimable (REQ-54), avec la mention IA (REQ-134, REQ-135) et la date de
   suppression des images (REQ-143).
4. 30 jours après la livraison, les images sont supprimées (REQ-140) ; le lien le dit (REQ-142).

Erreurs et cas vides :
- **Analyse échouée** (refus, plafond, délai) ou **contrôle échoué** : remboursement (REQ-103, REQ-104) et
  e-mail qui en donne la raison (REQ-123).
- **Pas livrée en 24 h** : remboursement (REQ-105).
- **Commande remboursée** : ses images d'étape sont supprimées (REQ-141).
- **Lien inconnu** : la page le dit, sans rien d'autre (REQ-125).
- **Deux ans après la livraison** : analyse et e-mail supprimés (REQ-126, REQ-127) ; la page dit que le
  pas-à-pas n'est plus disponible (REQ-128).
- **Rétractation** envoyée par la fonction en ligne : accusé de réception par e-mail (REQ-133).

### 3.10 Relire les 20 premières commandes (Grégory)

1. Une commande qui passe le contrôle automatique va en relecture tant que moins de 20 commandes ont été
   relues (REQ-106). Sa case reste sur le service jusqu'à la décision (source : conversation 2026-12-02).
2. Grégory reçoit l'e-mail « commande à relire » (REQ-107). Il ouvre la page livrée avec la case de la
   commande et note les étapes.
3. Il lance la commande de relecture « livrer » (REQ-108) ou « rembourser » (REQ-109) ; la case est alors
   supprimée (REQ-111).

Erreurs : **pas de décision 24 h après le paiement** : la commande est remboursée (REQ-105) et sa case
supprimée (REQ-111). **Redémarrage du service** : les commandes en analyse ou en relecture sont
remboursées (REQ-112).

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


### Appétit 2 — données communes des cas (proposé le 2026-12-02)

**Case de test entière** (synthétique, aucune case protégée) : case blanche de 300 × 200 px, cadre
(0, 0, 300, 200) ; personnage principal, d'une seule partie `p1` = rectangle noir plein x = 40 à 99,
y = 60 à 159 (6 000 px) ; éléments, dans cet ordre de la liste `elements` : texte `t1`, bulle `b1`, autre
personnage `p2`, trame `tr1`. Autre personnage `p2` = rectangle noir plein x = 200 à 239, y = 80 à 159 (3 200 px) ; bulle `b1` = contour d'un
pixel du rectangle x = 120 à 179, y = 10 à 49 (196 px) ; texte `t1` = segment y = 30, x = 130 à 169
(40 px), à l'intérieur du rectangle de `b1` ; trame `tr1` = points isolés aux x multiples de 4 de 0 à 296
et y = 184, 188, 192, 196 (300 px). Encre de la case : 9 736 px. Chaque zone est un rectangle grossier qui
englobe son élément ; `t1`, déclaré avant `b1`, prend ses 40 px (technical.md §4.7). Séquence :
`p1, b1, t1, p2, tr1` (proposed).

Les cas du service supposent un paiement, un modèle et un service d'e-mail **simulés** ; le temps est
contrôlé par le test (source : technical.md §5).

### Recomposition dans le navigateur (M1)

- **CA-50** (REQ-50) [retiré le 2026-12-08, repli de M1] — **Étant donné** la case de test entière, son analyse, et l'exemple Pepper&Carrot
  avec la sienne, **quand** la page livrée compose leurs pas-à-pas dans Chromium, **alors** chaque étape
  est identique, pixel pour pixel, à l'image de la même étape produite par le moteur en Python.
- **CA-51** (REQ-51) [retiré le 2026-12-08, repli de M1] — **Étant donné** une commande livrée dont la case est gardée sur l'appareil,
  **quand** l'acheteur ouvre le lien de la commande, **alors** aucune réponse reçue du service ne contient
  d'image : seulement la page, le moteur et l'analyse.
- **CA-52** (REQ-52) [retiré le 2026-12-08, repli de M1] — **Étant donné** le téléphone de référence (vivo Y33s) et une case synthétique de
  4 000 × 1 910 px avec son analyse, **quand** l'acheteur ouvre le lien de la commande, **alors** la
  dernière étape est composée au plus 30 s après l'ouverture.
- **CA-53** (REQ-53) — **Étant donné** un pas-à-pas de 30 étapes, sur un écran de 390 × 844 px, **quand**
  la page livrée l'affiche, **alors** une seule étape est visible à la fois.
- **CA-54** (REQ-54) — **Étant donné** un pas-à-pas affiché, **quand** l'acheteur demande l'impression,
  **alors** la boîte d'impression du navigateur s'ouvre et la mise en page imprimée contient toutes les
  étapes.
- **CA-55** (REQ-55) [retiré le 2026-12-08, repli de M1] — **Étant donné** une commande livrée ouverte dans un navigateur qui n'a jamais vu sa
  case, **quand** la page livrée se charge, **alors** elle demande la case et n'affiche aucune étape.
- **CA-56** (REQ-56) [retiré le 2026-12-08, repli de M1] — **Étant donné** une commande dont la case analysée mesure 1 200 × 573 px, **quand**
  l'acheteur redonne la même case réenregistrée en JPEG de qualité 70 à 2 400 × 1 146 px, **alors** la page
  la ramène à 1 200 × 573 px, les empreintes concordent et le pas-à-pas se compose.
- **CA-57** (REQ-57) [retiré le 2026-12-08, repli de M1] — **Étant donné** la commande de CA-56, **quand** l'acheteur redonne l'image de
  l'exemple, **alors** la page n'affiche aucune étape.
- **CA-58** (REQ-58) [retiré le 2026-12-08, repli de M1] — **Étant donné** la case refusée de CA-57, **quand** la page l'annonce, **alors**
  elle propose de demander le remboursement par e-mail, avec l'adresse du service et le numéro de la
  commande.
- **CA-59** (REQ-59) [retiré le 2026-12-08, repli de M1] — **Étant donné** une commande créée avec la case de test entière, **quand** le
  service reçoit la case, **alors** la commande porte une empreinte égale à celle que la page livrée
  calcule sur la même case.

### Fidélité entière (M2)

- **CA-60** (REQ-60) — **Étant donné** la case de test entière et son analyse, **quand** le moteur
  construit le pas-à-pas, **alors** chacun des 9 736 pixels d'encre est dessiné dans au moins une étape.
- **CA-61** (REQ-61) — **Étant donné** la case de test entière, **quand** le moteur construit le
  pas-à-pas, **alors** il affiche « 0 » ; avec une analyse d'où la trame `tr1` est retirée, il affiche
  « 300 ».
- **CA-62** (REQ-62) — **Étant donné** l'analyse de la case de test entière, où la bulle `b1` porte le
  titre « La bulle du haut », **quand** le moteur construit le pas-à-pas, **alors** une étape a ce titre et
  dessine les 196 px de la bulle.
- **CA-63** (REQ-63) — **Étant donné** la séquence `p1, b1, t1, p2, tr1`, **quand** le moteur construit
  le pas-à-pas, **alors** les étapes de ces éléments apparaissent dans cet ordre ; avec la séquence
  `tr1, p2, t1, b1, p1`, dans l'ordre inverse. Dans les deux cas, l'étape de `b1` dessine 196 px et
  celle de `t1` 40 px. Avec la séquence `p1, b1, t1, p2`, où `tr1` manque, le moteur refuse l'analyse avec
  un message qui nomme `tr1`.
- **CA-64** (REQ-64) — **Étant donné** une analyse qui ajoute un champ `masque` fait d'une grille de 0 et
  de 1, **quand** le moteur la lit, **alors** il la refuse avec un message qui nomme `masque` ; même refus
  pour un texte qui commence par `data:image/png;base64,`.
- **CA-144** (REQ-144) — **Étant donné** une analyse dont le texte d'un élément vaut
  `<ul><li>Le dos</li></ul><img src="data:image/png;base64,iVBORw0KGgo=">`, **quand** le moteur la lit,
  **alors** il la refuse avec un message qui nomme `img` ; même refus, qui nomme `script`, pour une
  préparation qui contient `<script>`, et, qui nomme `class`, pour `<b class="x">`. L'analyse d'exemple
  (`tests/donnees/exemple`) est lue sans refus.
- **CA-65** (REQ-65) — **Étant donné** la case de test entière, **quand** le prétraitement s'exécute,
  **alors** il remet une bulle dont la boîte englobante est x = 120 à 179, y = 10 à 49, un masque du texte
  qui contient les 40 px de `t1`, une trame dans la bande y = 184 à 196, et la liste des composantes.
- **CA-145** (REQ-145) — **Étant donné** une case de 300 × 200 px au papier gris uniforme à 200, qui porte
  un trait d'un pixel à 150 de x = 20 à 279, y = 100, et un aplat à 40 de x = 20 à 39, y = 20 à 39,
  **quand** le moteur calcule les couches, **alors** l'encre compte les 260 px du trait et les 400 px de
  l'aplat, et aucun pixel du papier. La case de test entière (noir sur blanc) garde ses 9 736 px.
- **CA-146** (REQ-146) — **Étant donné** la case de CA-145 et une analyse dont une partie couvre le trait
  et l'aplat, **quand** le moteur compose l'étape « Gommer et contrôle final », **alors** sur la feuille
  chaque pixel de l'aplat est plus sombre que chaque pixel du trait, chaque pixel du trait est plus sombre
  que le blanc, et tout pixel hors de l'encre est blanc.
- **CA-147** (REQ-147) — **Étant donné** l'analyse de la case de test entière où `p2` déclare deux parties,
  `p2h` (zone y = 75 à 119) et `p2b` (zone y = 120 à 164), et la séquence `p1, b1, t1, p2h, p2b, tr1`,
  **quand** le moteur construit le pas-à-pas, **alors** deux étapes portent les titres de `p2h` et `p2b`,
  dans cet ordre, aucune n'est vide, et leurs pixels réunis sont ceux de l'étape de croquis de `p2` sans
  parties. Avec la séquence `p1, b1, t1, p2h, tr1`, le moteur refuse l'analyse avec un message qui nomme
  `p2b` ; avec `p1, b1, t1, p2, tr1`, avec un message qui nomme `p2`.
- **CA-148** (REQ-148) — **Étant donné** la case de test entière, **quand** le moteur construit le
  pas-à-pas, **alors** les étapes « Repasser et noircir » de `b1`, `t1` et `p2` suivent les aplats du
  personnage, dans cet ordre, et portent leurs titres ; celle de `p2` dessine ses 3 200 px ; `tr1`, faite
  de points, n'en a pas ; aucune étape ne s'appelle « … : le reste de la case ».
- **CA-149** (REQ-149) — **Étant donné** l'analyse de la case de test entière où la trame `tr1` n'a ni
  `outil` ni `texte`, **quand** le moteur construit le pas-à-pas, **alors** l'étape de `tr1` affiche
  l'outil « HB, mine couchée » et un texte qui commence par « Ne dessine pas les points un par un » ; avec
  un `texte` déclaré, c'est ce texte qui s'affiche.

### Boucle d'analyse et coût (M3)

Tarifs de `claude-opus-5-5` : ceux du §4 « Coût d'une analyse ».

- **CA-70** (REQ-70) — **Étant donné** une analyse de 3 tours sur la case de test entière, **quand** on
  inspecte les requêtes envoyées au modèle simulé, **alors** l'image entière de la case apparaît dans un
  seul bloc, celui du premier message ; aucun tour suivant n'en ajoute.
- **CA-71** (REQ-71) — **Étant donné** une analyse de 3 tours, **quand** elle se termine, **alors** son
  journal compte 3 lignes, chacune avec les tokens d'entrée, d'écriture de cache, de lecture de cache et
  de sortie de son tour.
- **CA-72** (REQ-72) — **Étant donné** des tours qui totalisent 10 000 tokens d'entrée, 12 800 d'écriture
  de cache à 5 min, 50 000 de lecture de cache et 4 500 de sortie sur `claude-opus-5-5`, **quand**
  l'analyse se termine, **alors** la boucle affiche « 0,20 $ » (0,04 + 0,064 + 0,01 + 0,09).
- **CA-73** (REQ-73) — **Étant donné** cinq analyses de la boucle à 1,20 $, 4,10 $, 2,50 $, 3,00 $ et
  9,00 $, **quand** Grégory lance le script de coût sur les cinq, **alors** il lit la médiane « 3,00 $ ».
- **CA-74** (REQ-74) — **Étant donné** un plafond d'analyse de 20 000 tokens et un modèle simulé qui en
  produit 8 000 par tour, **quand** l'analyse tourne, **alors** elle s'arrête au plus tard au tour qui
  franchit le plafond, n'envoie plus de requête et porte l'état « échouée : plafond ».
- **CA-75** (REQ-75) — **Étant donné** un modèle simulé qui répond `stop_reason: "refusal"` au tour 2,
  **quand** l'analyse tourne, **alors** exactement 2 requêtes sont envoyées, à ce seul modèle, et l'analyse
  porte l'état « échouée : refus ».
- **CA-76** (REQ-76) — **Étant donné** un délai d'analyse de 20 min et un modèle simulé dont chaque tour
  dure 8 min, **quand** l'analyse tourne, **alors** elle s'arrête au plus tard à 20 min et porte l'état
  « échouée : délai ».

### Page de vente et commande

- **CA-80** (REQ-80) — **Étant donné** un visiteur qui ouvre la page de vente, **quand** elle est chargée,
  **alors** il voit la promesse, toutes les étapes de l'exemple, « 9,99 € » et un bouton « Commander ».
- **CA-81** (REQ-81) — **Étant donné** la page de vente publiée, **quand** on inventorie ses dessins et son
  texte visible, **alors** le seul dessin figuratif est l'exemple sous CC BY 4.0 et le texte ne contient
  aucun nom de la liste des séries tenue par Grégory (comme CA-33).
- **CA-82** (REQ-82) [retiré le 2026-12-08, repli de M1] — **Étant donné** un acheteur qui a choisi `case.png` sur la page de commande,
  **quand** il recharge la page sur le même appareil, **alors** sa case est toujours là.
- **CA-83** (REQ-83) — **Étant donné** la page de commande, **quand** l'acheteur choisit `notes.pdf`, ou un
  `case.png` tronqué à 100 octets, **alors** le fichier est refusé avec un message et le paiement reste
  impossible.
- **CA-84** (REQ-84) — **Étant donné** la page de commande chargée, **quand** on lit ses cases à cocher,
  **alors** l'une atteste la source licite de la case, non cochée.
- **CA-85** (REQ-85) — **Étant donné** la page de commande chargée, **quand** on lit ses cases à cocher,
  **alors** l'une atteste l'usage privé, non cochée.
- **CA-86** (REQ-86) — **Étant donné** la page de commande chargée, **quand** on lit ses cases à cocher,
  **alors** l'une atteste la majorité de l'acheteur, non cochée.
- **CA-87** (REQ-87) — **Étant donné** la page de commande chargée, **quand** on lit ses cases à cocher,
  **alors** l'une demande l'exécution immédiate et le renoncement au droit de rétractation, non cochée.
- **CA-88** (REQ-88) — **Étant donné** une case choisie et toutes les cases cochées sauf la majorité,
  **quand** l'acheteur demande à payer, **alors** aucune session de paiement n'est créée et le message
  nomme la case manquante.
- **CA-89** (REQ-89) — **Étant donné** une commande prête à payer, **quand** l'acheteur arrive au
  paiement, **alors** il ne peut pas payer sans accepter les CGV, dont le lien mène aux CGV publiées.
- **CA-90** (REQ-90) — **Étant donné** deux commandes, l'une avec une case de 500 × 300 px, l'autre de
  4 000 × 1 910 px, **quand** leurs sessions de paiement sont créées, **alors** chacune demande 9,99 €.
- **CA-91** (REQ-91) — **Étant donné** la commande C-1 en attente de paiement, **quand** le prestataire de
  paiement confirme le paiement de C-1, **alors** C-1 passe à l'état « en analyse ».
- **CA-92** (REQ-92) — **Étant donné** la commande C-2 dont la case a été reçue, **quand** sa session de
  paiement expire sans paiement, **alors** la case de C-2 n'existe plus sur le service et aucune analyse
  n'a été lancée.
- **CA-94** (REQ-94) — **Étant donné** les e-mails de confirmation, « prêt », de remboursement et
  d'accusé de rétractation d'une commande dont l'analyse nomme une série dans ses textes, **quand** on les
  lit, **alors** aucun ne contient un nom de la liste des séries tenue par Grégory.
- **CA-93** (REQ-93) — **Étant donné** la page de vente, la page de commande et la page livrée, **quand**
  on inventorie leurs champs, **alors** aucun ne demande d'information sur un enfant.

### Contrôle, relecture et remboursement

- **CA-100** (REQ-100, REQ-103) — **Étant donné** une analyse sans `cadre`, **quand** elle se termine,
  **alors** le contrôle automatique échoue et la commande est remboursée.
- **CA-101** (REQ-101) — **Étant donné** l'analyse de la case de test entière d'où `tr1` est retirée,
  **quand** le contrôle automatique s'exécute, **alors** il échoue en comptant 300 pixels non dessinés.
- **CA-102** (REQ-102) — **Étant donné** un pas-à-pas dont une étape dessine un pixel blanc de la case,
  **quand** le contrôle automatique s'exécute, **alors** il échoue.
- **CA-103** (REQ-103) — **Étant donné** la commande C-3 dont le contrôle échoue, **quand** le service
  traite l'échec, **alors** un remboursement de 9,99 € est demandé au prestataire de paiement et C-3 porte
  l'état « remboursée ».
- **CA-104** (REQ-104) — **Étant donné** la commande C-4 dont l'analyse porte l'état « échouée : refus »,
  **quand** le service traite l'échec, **alors** C-4 est remboursée.
- **CA-105** (REQ-105) — **Étant donné** la commande C-5 payée le 2026-12-10 à 10 h 00 et en relecture,
  **quand** il est 2026-12-11 9 h 59, **alors** elle n'est pas remboursée ; à 10 h 00, elle l'est.
- **CA-106** (REQ-106) — **Étant donné** 19 commandes relues, **quand** C-20 passe le contrôle, **alors**
  elle passe à l'état « en relecture » ; **étant donné** 20 commandes relues, **quand** C-21 passe le
  contrôle, **alors** elle est livrée.
- **CA-107** (REQ-107) — **Étant donné** C-20 qui passe en relecture, **quand** le service la met en
  relecture, **alors** un e-mail part vers l'adresse de Grégory avec le numéro C-20.
- **CA-108** (REQ-108) — **Étant donné** C-20 en relecture, **quand** Grégory lance « livrer » sur C-20,
  **alors** C-20 porte l'état « livrée ».
- **CA-109** (REQ-109) — **Étant donné** C-20 en relecture, **quand** Grégory lance « rembourser » sur
  C-20, **alors** C-20 est remboursée.
- **CA-110** (REQ-110) — **Étant donné** 20 commandes relues, **quand** C-30 est livrée après le contrôle,
  ou remboursée après une analyse échouée, **alors** sa case n'existe plus sur le service.
- **CA-112** (REQ-112) — **Étant donné** C-7 à l'état « en analyse » et C-8 « en relecture », **quand** le
  service redémarre, **alors** C-7 et C-8 sont remboursées avec la raison « redémarrage ».
- **CA-111** (REQ-111) — **Étant donné** C-20 en relecture, **quand** Grégory la livre, ou quand elle est
  remboursée par CA-105, **alors** sa case n'existe plus sur le service.

### Livraison, suivi et conservation

- **CA-120** (REQ-120) — **Étant donné** la commande C-6, **quand** son paiement est confirmé, **alors** un
  e-mail part vers l'adresse saisie au paiement, avec le lien de la commande.
- **CA-121** (REQ-121) — **Étant donné** l'e-mail de CA-120, **quand** on le lit, **alors** il reprend le
  texte de la case d'exécution immédiate et de renoncement cochée par l'acheteur.
- **CA-122** (REQ-122) — **Étant donné** C-6 qui passe à l'état « livrée », **quand** le service la livre,
  **alors** un e-mail part vers l'acheteur avec le lien de la commande.
- **CA-123** (REQ-123) — **Étant donné** C-4 remboursée après un refus, **quand** le service la rembourse,
  **alors** l'e-mail envoyé contient « Cette case n'a pas pu être analysée ».
- **CA-124** (REQ-124) — **Étant donné** C-6 à l'état « en analyse », **quand** l'acheteur ouvre son lien,
  **alors** la page livrée affiche cet état ; une fois C-6 livrée, elle affiche le pas-à-pas.
- **CA-125** (REQ-125) — **Étant donné** un lien de commande inventé, **quand** on l'ouvre, **alors** la
  page dit que le lien est inconnu et n'affiche ni état, ni numéro, ni e-mail.
- **CA-126** (REQ-126) — **Étant donné** C-6 livrée le 2026-12-10, **quand** il est 2028-12-09, **alors**
  son analyse existe encore ; le 2028-12-10, elle n'existe plus.
- **CA-127** (REQ-127) — **Étant donné** C-6 dont l'analyse est supprimée le 2028-12-10, **quand** on
  cherche l'e-mail de l'acheteur de C-6 sur le service, **alors** il n'existe plus.
- **CA-128** (REQ-128) — **Étant donné** C-6 après le 2028-12-10, **quand** l'acheteur ouvre son lien,
  **alors** la page dit que le pas-à-pas n'est plus disponible.

### Images d'étape composées par le service (repli de M1)

- **CA-137** (REQ-137) — **Étant donné** C-6 payée avec la case de test entière et son analyse, **quand**
  le contrôle réussit, **alors** la commande a une image par étape, identique à celle que le moteur
  compose en Python sur la même case et la même analyse, et le service n'a plus la case.
- **CA-138** (REQ-138) — **Étant donné** C-6 livrée, **quand** l'acheteur ouvre son lien sur un second
  navigateur qui n'a jamais vu la case, **alors** la page affiche les images d'étape de C-6.
- **CA-139** (REQ-139) — **Étant donné** C-6 et C-7 livrées, **quand** on demande une image d'étape de C-6
  sous le lien de C-7, ou sans lien, **alors** le service répond « introuvable » sans image.
- **CA-140** (REQ-140) — **Étant donné** C-6 livrée le 2026-12-10, **quand** il est 2027-01-09, **alors**
  ses images d'étape existent encore ; **quand** il est 2027-01-10, **alors** elles sont supprimées.
- **CA-141** (REQ-141) — **Étant donné** C-20 en relecture, avec ses images d'étape, **quand** Grégory la
  rembourse, **alors** ses images d'étape sont supprimées.
- **CA-142** (REQ-142) — **Étant donné** C-6 dont les images sont supprimées le 2027-01-10, **quand**
  l'acheteur ouvre son lien, **alors** la page dit que les images ne sont plus disponibles depuis le
  10 janvier 2027, sans image.
- **CA-143** (REQ-143) — **Étant donné** C-6 livrée le 2026-12-10, **quand** on lit sa page livrée et son
  e-mail « prêt », **alors** chacun donne le 10 janvier 2027 comme date de suppression des images ; la
  politique de confidentialité donne la durée de 30 jours.

### Conformité

- **CA-130** (REQ-130) — **Étant donné** la page de vente, **quand** on lit ses liens, **alors** on trouve
  les mentions légales, les CGV et la politique de confidentialité, chacun menant à une page publiée.
- **CA-131** (REQ-131) — **Étant donné** la politique de confidentialité, **quand** on la lit, **alors**
  elle contient « Anthropic », « États-Unis » et « clauses contractuelles types ».
- **CA-132** (REQ-132) — **Étant donné** la page de vente et une page livrée, **quand** on lit leurs
  liens, **alors** chacune porte « Se rétracter du contrat ici ».
- **CA-133** (REQ-133) — **Étant donné** un acheteur qui envoie sa rétractation pour C-6 par cette
  fonction, **quand** le service la reçoit, **alors** un e-mail d'accusé de réception part vers lui avec le
  numéro C-6 et la date de réception.
- **CA-134** (REQ-134) — **Étant donné** une page livrée, **quand** on la lit, **alors** elle affiche
  « Réalisé avec l'aide d'une IA (Anthropic Claude) ».
- **CA-135** (REQ-135) — **Étant donné** une page livrée, **quand** on inspecte son document, **alors** il
  contient `<meta name="ai-generated" content="Anthropic Claude">` (valeur proposée, question Q12).
- **CA-136** (REQ-136) — **Étant donné** la page de vente, **quand** on la lit, **alors** elle donne
  l'adresse de retrait.

## 5. Hors périmètre

### 5.1 Appétit 1

Délibérément absent de l'appétit 1 (historique ; l'appétit 2 lève une partie de ces no-gos, voir §5.2) :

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

### 5.2 Appétit 2 (proposé le 2026-12-02)

Levés par l'appétit 2 : encaisser, micro-entreprise, analyser la case d'un acheteur, clé d'API, nom de
domaine, page de commande réelle, serveur, Stripe, plusieurs personnages, trames (source :
docs/cadrage/appetit-2/03-pitch.md §3 ; docs/cadrage/appetit-2/01-probleme.md « Fidélité entière »).

Les autres no-gos de l'appétit 1 restent : publicité payante, galerie, images générées, points posés à la
main ((proposed) : le pitch v2 ne les lève pas).

Délibérément absent (source : docs/cadrage/appetit-2/03-pitch.md §5, sauf mention) :

- ~~**Livrer l'encre de la case depuis le service** (no-go 1), tant que M1 tient.~~ Levé le 2026-12-08 : porte M1
  échouée, repli appliqué (ADR-0014).
- **Ouvrir sans la fidélité entière** (no-go 2).
- **Prix modulé, abonnement, packs, prix libre, case gratuite** (no-go 3).
- **Kit dans l'IA de l'acheteur, appli native, Etsy, Gumroad, Fiverr** (no-go 4).
- **Avocat, RC Pro avec option PI** (no-go 5).
- **Nom de série ou case protégée dans la page, le référencement ou les messages** (no-go 6).
- **Batch API et Files API pour l'analyse** (no-go 7).
- **Ventes aux mineurs, couleur, vidéo** (no-go 8).
- **Diffusion C2 de la fausse porte** (no-go 9).
- **Traits crayonnés pâles comptés comme encre ; report de la case en pleine page A4** (source :
  docs/cadrage/appetit-2/01-probleme.md « Fidélité entière, périmètre », « non retenus à ce stade »).
- **Réutilisation des analyses d'une même case par empreinte** (source : docs/cadrage/appetit-2/02-recherche.md,
  leviers écartés, « pas avant d'avoir un volume »).
- **Interface d'administration web** : la relecture passe par une commande locale (source : conversation
  2026-12-02).
