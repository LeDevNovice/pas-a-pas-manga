# 03 — Le pitch (v4.2, 2026-11-30)

Légende : `[dit]` = Grégory l'a dit (avec la date) · `[source]` = lien ou document · `[hypothèse]` = à vérifier.
Registre consolidé : `registre.md`. Preuves : `01-probleme.md` et `02-recherche.md` (recherches 1 à 10). Tests : `test-goku/` (v1 et v2), `test-aveugle-itachi/`.

**Historique** : les versions v1 à v4.1 du pitch ont été relues par un critique et refaçonnées. Elles ont été supprimées le 2026-11-30 à la demande de Grégory. Ce qui en reste d'utile est dans le registre, les recherches et le §7.

**Décision** `[dit 2026-11-30]` : **CONTINUER** avec cette v4.2. Elle intègre sept corrections tirées de la dernière relecture, **sans nouvelle relecture**. Les autres constats sont acceptés comme risques d'exécution (§7).

## L'envie, et ce que ce pitch en fait

- **L'envie** `[dit 2026-11-30]` : un **service web payant, pour adultes**. On y dépose sa case de manga et on reçoit un pas-à-pas fidèle et détaillé, comme ceux de Goku et d'Itachi.
- **Les contraintes** `[dit 2026-11-30]` :
  - moins de 100 €, avec l'abonnement Claude Pro si possible ;
  - **6 semaines**, à 5 à 8 h par semaine ;
  - **aucun statut** pour encaisser ;
  - l'audience @LeDevNovice n'est « pas un vrai catalyseur » ;
  - la demande se mesure par **des inscriptions seulement** ;
  - **l'avocat et le budget du service se décident à la fin de la preuve** ;
  - **Grégory juge seul la qualité, avec une grille, sans étalon**.
- **Ce que ce pitch en fait** : deux appétits.
  - **L'appétit 1 (ce pitch)** est une **preuve à coût nul** de 6 semaines.
  - **L'appétit 2** (le service payant, ou le kit) n'est décidé qu'à la fin de cette preuve (§6, sans engagement).

---

## 1. Problème

*Énoncé validé par Grégory le 2026-11-28.*

- **Qui** : des amateurs qui aiment reproduire des dessins de manga qu'ils choisissent eux-mêmes, sans connaître les méthodes de construction.
- **Ce qui se passe** :
  - Ils recopient directement les traits définitifs. Une erreur de proportion ou de placement, surtout sur le visage, ne se voit qu'en cours de route, et le dessin finit abandonné. Cas réel : Grégory `[dit 2026-11-28]`.
  - Ils renoncent aux modèles qui leur plaisent mais qui ont l'air trop difficiles.
  - Les tutos pas-à-pas n'existent que pour les dessins choisis par leurs auteurs `[dit 2026-11-28]`.
- **Pourquoi** : copier directement produit des erreurs systématiques de taille et de placement. Un échafaudage avant le contour, des repères, des rapports simples et des vérifications y répondent `[source : 02-recherche.md, recherche 2]`.
- **L'existant** : au moins 8 applis « image → tuto » existent. Elles génèrent des étapes qui dérivent, et aucune ne montre une construction fidèle à une case de manga `[source : 02-recherche.md, recherche 1]`. Ce n'est pas vérifié en main.
- **Preuves du besoin** : Grégory seul. H1, H2 et H22 ne sont pas prouvées.
- **But** `[dit 2026-11-28]` : réussir chaque modèle choisi, avec un guidage maximal.

---

## 2. Appétit (appétit 1 : la preuve)

| | Valeur |
|---|---|
| **Travail** | **6 semaines, 30 h**, soit 5 h par semaine, le bas de la fourchette dite `[dit 2026-11-30]`. Les semaines à plus de 5 h financent seulement les tâches **facultatives** (en fin de section). |
| **Attente possible ensuite** | Si une mesure n'est pas concluante, le bilan peut décider d'une **attente de 3 semaines**, avec au plus **2 h** de travail : finir et noter les analyses bloquées par les limites de Pro. La page reste en ligne. Ensuite, on relit le tableau (§3, ligne 4). |
| **Argent** | **0 € en plus** de l'abonnement Claude Pro déjà payé. Plafond absolu : **20 €** de crédits d'usage, seulement si les limites de Pro bloquent une analyse. |
| **Hors des heures comptées** | Le dessin de Goku pour P5 (temps de loisir), **avec une échéance : la fin de la semaine 6**. La relecture de son contrat de travail (A0, une démarche personnelle). |
| **Ce qui existe à la fin** | Les chiffres des cinq portails et une décision écrite. Aucun service ouvert, aucune vente. |

### Le plan, tenu à 5 h par semaine

| Semaine | Travail (heures) | Livrable vérifiable |
|---|---|---|
| **1** (5 h) | **A1.** Écrire **avant tout résultat**, daté, dans le dépôt : la règle de choix des cases, la grille de notation et les seuils des portails (1 h).<br>**A2.** Repérer 3 ou 4 communautés de dessin, lire leurs règles d'autopromotion et noter leur taille. Choisir le service de formulaire gratuit de la fausse porte (0,5 h).<br>**A3.** Noter avec la grille les étapes de construction de Goku v2 et d'Itachi, pour s'étalonner (1,5 h).<br>**A4.** Préparer le dossier d'analyse sur son poste (la copie du test à l'aveugle) et un script qui lit les journaux de Claude Code et convertit les tokens en coût d'API (2 h). | La règle, la grille et les seuils, datés. La liste des communautés. Le service de formulaire choisi. Le script de coût. |
| **2** (5 h) | **B1.** Le moteur gère nativement les **lignes de séparation** dans un aplat. **Temps limité à 5 h** : à la fin, on fige le moteur (tag), fini ou non, et on le note. | Le moteur figé. |
| **3** (5 h) | **B2.** Trois analyses, une par fenêtre de 5 h de l'abonnement : la **case d'exemple Pepper&Carrot** d'abord, puis les cases 1 et 2 (1,5 h d'attention).<br>**B2'.** **Noter l'exemple avec la grille avant toute publication** (0,5 h). S'il échoue, une deuxième case Pepper&Carrot le remplace, et la page sort au début de la semaine 4.<br>**C1.** La fausse porte : une page statique avec l'exemple noté, le prix, le bouton, l'aveu au clic, le formulaire et un lien de suivi par canal (3 h). | L'exemple noté. Trois analyses chiffrées. La page en ligne en fin de semaine. |
| **4** (5 h) | **B3.** Les cases 3, 4 et 5 (1,5 h d'attention).<br>**C2.** Diffusion dans les communautés repérées en A2, avec un lien de suivi par communauté (1,5 h).<br>**B4.** Noter les cases 1 et 2 (2 h). | Le coût de 5 cases. La page diffusée. |
| **5** (5 h) | **B4.** Noter les cases 3 à 5 (1,5 h).<br>**B5.** **Relancer la case 1 avec le même moteur figé** (0,5 h d'attention), puis le script de comparaison de la stabilité (1 h).<br>**D2.** Essai du **kit** dans l'appli Claude, sur la case d'exemple (2 h). | P1, P2, P3 et D2 chiffrés. |
| **6** (5 h) | Relance de la diffusion (0,5 h).<br>**C3.** Deux échanges de 20 minutes avec des inscrits volontaires (1,5 h).<br>Bilan des cinq portails, application du tableau, mise à jour du registre et du cadrage (3 h). | La décision, écrite. |

**Total : 30 h.** La demande se mesure pendant environ 3 semaines.

**Facultatif**, seulement les semaines où Grégory dispose de plus de 5 h, dans cet ordre :
1. Un troisième échange (0,7 h).
2. Une relance de diffusion supplémentaire.
3. L'essai Pyodide D1 (2 h), utile seulement pour l'architecture du service.

Aucun portail ni aucune ligne du tableau ne dépend d'une tâche facultative.

---

## 3. Solution (à gros traits)

### Ce qu'on réutilise tel quel

- **Le dossier du test à l'aveugle** : la consigne, `PRINCIPES.md`, `SCHEMA.md` et les outils (grilles, surimpressions, mesures, couches, vérificateur, moteur de rendu). Sur Itachi, une IA seule a produit avec lui une analyse complète : 14 repères, 22 parties, 4 contrôles, 0 px d'encre non couvert `[source : test-aveugle-itachi/README.md]`.
- **La page Goku v2** : 33 écrans, une partie par étape à partir du visage. Elle a été faite en réponse à la remarque de Grégory sur l'étape 8, qui allait trop vite (`test-goku/README.md`, v2). P5 la met à l'épreuve. C'est une page faite en session, pas une sortie du moteur figé : P5 teste le **format**, pas chaque page produite.
- **Le principe** : le dessin n'est jamais inventé, il n'y a ni image ni vidéo générée, et les étapes couvrent 100 % de l'encre sans aucun pixel ajouté.

### Où les analyses tournent `[source : 02-recherche.md, recherche 10]`

- Dans **le Claude Code de Grégory, sur son abonnement Pro**, avec Opus : un usage individuel autorisé.
- Les cases viennent de **ses propres volumes achetés**, pour son étude privée. Rien n'est publié, sauf l'exemple sous licence libre.
- **Le coût est estimé, pas payé** : tokens des journaux × prix d'API d'Opus 5.5. Les 9 $ d'Itachi ont été mesurés autrement : la comparaison n'est qu'**indicative**. Une boucle écrite sur l'API (appétit 2) n'aura pas exactement les mêmes frais.

### La règle de choix des cases (écrite en semaine 1)

- 5 volumes de 5 séries différentes, parmi ceux que Grégory possède.
- Pour chacun, une page tirée au sort.
- On prend la première case où un seul personnage occupe au moins un tiers de la case, avec le visage visible. S'il n'y en a pas, on passe à la page suivante.
- Les cases sont en noir et blanc, numérisées proprement.

### L'exemple public

- C'est une case de **Pepper&Carrot**, publiée sous CC BY 4.0, créditée à David Revoy, sans laisser entendre qu'il soutient le projet `[source : 02-recherche.md, recherche 10, §6]`.
- On utilise de préférence le calque de traits des fichiers sources `[hypothèse]`.
- **Il est noté avec la grille avant d'être publié** (semaine 3). S'il échoue, une deuxième case le remplace. Si celle-ci échoue aussi, la page sort avec la meilleure des deux, et le bilan le signale.

### Les cinq portails (décidés avant, écrits en semaine 1)

| # | Portail | Mesure | Résultat |
|---|---|---|---|
| **P1** | **Qualité** (H18) | Pour chaque case analysée :<br>**(a)** le vérificateur automatique : 100 % de l'encre couverte, 0 pixel ajouté, chaque repère sur l'encre ou à moins de 0,2 cm, chaque position écrite = la mesure sur le trait ;<br>**(b)** la grille de Grégory, **par case** : les étapes 00 à 07, les contrôles et 3 parties tirées au sort. Une étape notée « fausse » doit nommer l'erreur ;<br>**(c)** la stabilité : **la case 1 relancée avec le même moteur figé**, au moins 80 % des repères communs à moins de 0,5 cm d'une analyse à l'autre. | **Réussi** : au moins 4 cases analysées, **au plus 1** qui échoue, et (c) réussi. Une case échoue si (a) échoue, si une étape de construction est fausse, ou si plus d'1 partie sur 3 est fausse.<br>**Échoué** : au moins 2 cases échouent, ou (c) échoue.<br>**Non concluant** : moins de 4 cases analysées, ou la relance de (c) n'a pas pu être faite. |
| **P2** | **Coût** (H19) | Le coût médian estimé des cases analysées (et, à titre indicatif seulement, l'écart avec les 9 $ d'Itachi) | **≤ 4,5 $** : rentable. **4,5 à 6,7 $** : équilibre. **Au-dessus de 6,7 $** : trop cher pour un service hébergé à 9,99 €. |
| **P3** | **Refus** (H21) | Les refus du modèle sur toutes les analyses (environ 8, selon le déroulé) | **Alerte** au moindre refus. **Zéro refus ne prouve pas** que le taux de refus est faible : un taux réel de 15 % passerait inaperçu une fois sur trois environ. |
| **P4** | **Demande** (H31, H1, H2) | **Dénominateur** : les visites venues des liens de suivi des communautés de dessin (GoatCounter). L'audience de Grégory a son propre lien et est comptée à part. Un champ « d'où venez-vous ? » sert de recoupement.<br>**Numérateur** : les inscriptions **avec précisions** venues de ces communautés : e-mail, case voulue, prix accepté, abonnement payant à Claude / ChatGPT / aucun.<br>**Échanges** : 2 prévus. | **Demande** : au moins 200 visites ciblées, au moins 5 % d'inscriptions avec précisions, **et** 2 échanges qui racontent un échec récent de copie et veulent **leur** case.<br>**Faible** : 2 à 5 % ; **ou** au moins 5 %, mais moins de 2 échanges ont pu avoir lieu ou les échanges ne confirment pas.<br>**Aucune** : moins de 2 % sur au moins 200 visites ciblées.<br>**Non concluante** : moins de 200 visites ciblées. |
| **P5** | **Dessin** (H5, H6, H20) | Grégory dessine Goku avec la page v2, **jusqu'à la fin de la semaine 6**. Pour chaque étape, il note s'il l'a comprise, s'il a su mesurer les contrôles, et où il décroche, s'il décroche. | **Réussi** : il termine et juge le résultat réussi, ou il n'a pas fini faute de temps, sans aucune étape notée « incompréhensible » ou « impossible à mesurer ».<br>**Échoué** : au moins une étape est notée ainsi.<br>**Non concluant** : il n'a pas commencé, ou trop peu avancé pour atteindre l'étape 08. |

**P4 ne mesure qu'une intention** `[dit 2026-11-30 : inscriptions seulement]`. H22, payer 8 à 10 €, reste ouverte jusqu'à l'appétit 2.

### La fausse porte (sans paiement, honnête)

- **La page** (GitHub Pages, gratuite) contient :
  - la promesse ;
  - l'exemple Pepper&Carrot, noté ;
  - le prix, 9,99 € ;
  - un bouton « Commander ».
- **Au clic**, le visiteur lit tout de suite : « Ce n'est pas encore ouvert, et rien ne vous sera demandé. » Le formulaire de précisions suit.
- **Le formulaire** passe par **un service de formulaire gratuit**, choisi en semaine 1 (la page étant statique, les réponses sont stockées chez lui). Il est nommé dans la mention RGPD, avec le lieu d'hébergement des données `[hypothèse : son offre gratuite suffit pour quelques dizaines de réponses]`.
- **RGPD** :
  - un consentement explicite ;
  - un but limité : prévenir de l'ouverture et proposer un échange ;
  - les e-mails sont supprimés au plus tard 6 mois après le bilan ;
  - la mesure d'audience se fait sans cookie (GoatCounter).
- **Aucune case protégée, aucun nom de série** dans la page ni dans les messages.
- **La diffusion** : un message de retour d'expérience, qui annonce le lien avec le projet et respecte les règles de chaque communauté.

### L'essai du kit (D2)

- Le dossier d'analyse est chargé comme skill dans l'appli Claude de Grégory et lancé sur la case d'exemple.
- **Réussi** si le pas-à-pas sort sans refus et passe P1(a), en une seule session, sans dépasser la limite d'usage d'une fenêtre de 5 h.
- **Limite connue** : la case d'exemple est libre de droits, donc D2 ne dit rien du risque de refus sur une case protégée (c'est le rôle de P3).
- `[hypothèse]` Dans le kit, c'est l'utilisateur qui fait analyser sa case par son propre fournisseur, et le service ne copie rien. Ce serait à confirmer si le kit était retenu.

### Le tableau de décision (fin de semaine 6)

On le lit de haut en bas : **la première ligne dont la condition est vraie décide**. Aucune ligne ne mène par défaut au service payant.

| # | Si… | Alors… |
|---|---|---|
| 0 | A0 a révélé une clause qui interdit l'activité | **Pas de vente.** Le projet reste un outil personnel, ou un kit gratuit. |
| 1 | P1 échoué | **Arrêter le produit automatique.** L'outil reste personnel. |
| 2 | P4 = aucune demande | **Arrêter le service.** L'outil reste personnel, et le kit est éventuellement publié **gratuitement**. |
| 3 | P5 échoué | **Refaçonner le format de la page** (un appétit court), puis refaire P5 avant toute autre décision. |
| 4 | P1, P4 ou P5 non concluant | **Attendre 3 semaines** (au plus 2 h de travail, §2), puis relire ce tableau. Après l'attente :<br>- P1 se juge sur les cases réellement analysées, s'il y en a au moins 3, avec **0 échec** et (c) réussi si la relance a pu être faite ; sinon, P1 compte comme échoué ;<br>- P4 encore non concluante compte comme « faible » ;<br>- P5 encore non concluant → ligne 8. |
| 5 | P3 en alerte (au moins un refus) | **Appétit 2 = mesurer le refus** : 20 analyses sur des cases protégées, avant tout service **et** tout kit, puisque le kit fait tourner le même modèle sur les mêmes cases. |
| 6 | P4 = faible | **Pas de service payant.** Si D2 a réussi : un **kit gratuit**, pour apprendre davantage. Sinon, l'outil reste personnel. |
| 7 | P2 au-dessus de 6,7 $ | Si D2 a réussi **et** qu'au moins 3 inscrits ont un abonnement payant à Claude : **appétit 2 = le kit payant** (avec la micro-entreprise). Sinon : **appétit 2 = réduire le coût**, avec une nouvelle mesure, et aucun service avant. |
| 8 | P1 réussi, P4 = demande, P5 réussi, P2 ≤ 6,7 $, P3 sans alerte | **Appétit 2 = le service payant**, pitché à part, sous réserve de la décision de Grégory sur l'avocat et le budget (§6). Si P2 est au-dessus de 4,5 $, l'appétit 2 commence par réduire le coût. |
| 9 | Aucune des lignes ci-dessus (dont P5 encore non concluant après l'attente) | **Grégory décide lui-même** et écrit pourquoi. |

---

## 4. Pièges

| # | Piège | Comment on l'évite |
|---|---|---|
| 1 | **Les limites de Pro.** Une analyse comme Itachi consomme environ 317 000 tokens d'Opus, et la limite de la semaine n'est pas publiée en tokens. | Une analyse par fenêtre de 5 h, réparties sur les semaines 3 à 5. En cas de blocage : jusqu'à 20 € de crédits, soit environ 2 analyses au prix de l'API. Au-delà, « non concluant », puis ligne 4. **Aucun portail n'est réécrit.** |
| 2 | **B1 dépasse 5 h, ou le moteur figé reste incomplet.** | Le temps est limité. Si P1(a) échoue sur plusieurs cases à cause du moteur et non de l'IA, le bilan le signale, et la ligne 1 s'applique au moteur, pas à l'idée. |
| 3 | **Grégory conçoit, choisit et note**, alors que c'est le placement qu'il voit mal. | **Biais accepté** `[dit 2026-11-30 : sans étalon]`. Atténué par la règle de choix datée, une grille qui oblige à nommer l'erreur, le contrôle automatique et la stabilité. Le bilan rappelle ce biais à côté de P1. |
| 4 | **La fausse porte paraît trompeuse.** | Aveu au premier clic, aucun faux paiement, et le respect des règles de chaque communauté. |
| 5 | **Pas assez de visites ciblées**, ou des communautés qui refusent le lien. | La taille des communautés et leurs règles sont notées en A2. Si c'est non concluant : ligne 4. |
| 6 | **Le coût mesuré dans Claude Code n'est pas celui d'une boucle sur l'API.** | P2 donne un ordre de grandeur. L'appétit 2 mesurera sa propre boucle. |
| 7 | **Le modèle refuse.** | Ligne 5. Le message n'est jamais reformulé pour contourner un refus. |
| 8 | **La demande mesurée vise une offre que le droit pourrait limiter.** | C'est assumé `[dit 2026-11-30]` : l'avocat se décide à la fin de la preuve. La demande mesurée resterait utile au kit. |
| 9 | **La notation ou la page prennent plus de temps que prévu.** | Grégory peut monter à 6 ou 8 h ces semaines-là `[dit 2026-11-30 : 5 à 8 h]`. Sinon, la notation des cases 3 à 5 passe en semaine 6, à la place de la relance de diffusion. |

---

## 5. No-gos de l'appétit 1

| # | No-go | Condition qui le ferait revenir |
|---|---|---|
| 1 | **Encaisser quoi que ce soit** (précommande, prix libre, kit payant) ou créer la micro-entreprise `[dit 2026-11-30 : inscriptions seulement]` | Lignes 7 ou 8 du tableau, dans l'appétit 2 |
| 2 | Analyser la case de quelqu'un d'autre (abonnement à usage individuel) | Appétit 2 |
| 3 | Publier une case protégée, ou une page tirée d'une case protégée | Une licence |
| 4 | Clé d'API, nom de domaine, avocat, publicité payante | Appétit 2, sur décision de Grégory |
| 5 | Page de commande réelle, serveur, Stripe | Ligne 8 |
| 6 | Distribuer le kit | Lignes 2, 6 ou 7 |
| 7 | Points posés à la main dans le produit, images générées, mineurs, galerie, plusieurs personnages, trames, couleur | Une demande explicite des futurs utilisateurs |

---

## 6. Esquisse de l'appétit 2 (sans engagement)

- **Service payant** (ligne 8) :
  - une commande sur une page web, une analyse transitoire, une livraison sous 24 h, un plafond de commandes, aucune case dans la communication ;
  - une boucle d'agent **écrite sur l'API** (on ne fait pas tourner Claude Code pour des clients) ;
  - une micro-entreprise en franchise de TVA ;
  - un médiateur de la consommation, **obligatoire** dès qu'on vend à des particuliers (environ 25 € HT pour 3 ans) ;
  - le paiement par carte, qui donne la preuve de H22.

  **L'avocat (une assurance, pas une obligation) et le budget sont décidés par Grégory à ce moment-là** `[dit 2026-11-30]`.
- **Kit** (ligne 7, ou gratuit en lignes 2 et 6) : le skill que l'utilisateur fait tourner dans son propre Claude. Pas de serveur, pas de coût d'IA pour Grégory. Le public est plus étroit.
- **Mesure du refus** (ligne 5) : 20 analyses sur des cases protégées, avant tout le reste.

---

## 7. Ce que la v4.2 corrige, et ce qu'elle accepte

**Les sept corrections** (dernière relecture, v4.1) :

1. **La stabilité se mesure sur la case 1 relancée avec le même moteur.** On ne prétend plus mesurer l'avant et l'après de B1 : la comparaison avec les 9 $ d'Itachi n'est qu'indicative.
2. **L'exemple est noté avant d'être publié** (semaine 3), avec une deuxième case de repli.
3. **Aucun encaissement dans l'appétit 1**, y compris le prix libre : le kit reste gratuit tant qu'il n'y a pas de statut (lignes 2 et 6, no-go 1).
4. **Un refus du modèle ne mène plus au kit**, qui hérite du même risque. Il mène à mesurer le refus (ligne 5).
5. **P5 a une échéance** (fin de la semaine 6) et un état « non concluant ».
6. **Les états manquants sont complétés** :
   - P1 après l'attente ;
   - moins de 2 échanges, qui donne une demande « faible » ;
   - les 2 h prévues pendant l'attente ;
   - P5 non concluant après l'attente.
7. **Les e-mails passent par un service de formulaire gratuit**, nommé dans la mention RGPD.

**Les autres constats, acceptés comme risques d'exécution** `[dit 2026-11-30]` :
- la grille ne voit pas forcément une construction fausse posée sur l'encre (biais accepté, piège 3) ;
- le kit pourrait ne pas tourner dans l'appli Claude (c'est ce que D2 mesure) ;
- le calque Pepper&Carrot est une hypothèse ;
- les communautés peuvent refuser le lien ;
- le seuil « 3 abonnés Claude » est arbitraire ;
- la notation et la page sont serrées (piège 9) ;
- les limites de Pro sont inconnues (piège 1).
