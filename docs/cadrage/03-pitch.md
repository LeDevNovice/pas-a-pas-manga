# 03 — Le pitch

Légende : `[dit]` = Grégory l'a dit (avec la date) · `[source]` = lien ou document · `[hypothèse]` = à vérifier.
Registre consolidé : `registre.md`. Détail des preuves : `01-probleme.md` et `02-recherche.md`.

**Sortie de référence** : `test-goku/pas-a-pas-goku-ssj.html`, le pas-à-pas fait à la main sur la case de Goku (préparation + 13 étapes dont 3 contrôles). La V1 doit produire **automatiquement l'équivalent de cette page** pour une case importée par l'utilisateur. Grégory l'a jugée « excellente » `[dit 2026-11-28]` et l'a choisie comme référence du pitch `[dit 2026-11-28]`.

---

## 1. Problème

**Qui** : des amateurs qui aiment reproduire des dessins de manga qu'ils choisissent eux-mêmes, sans connaître les méthodes de construction.

**Ce qui se passe aujourd'hui** :
- Ils recopient directement les traits définitifs, à l'instinct, depuis une référence affichée en plein écran `[dit 2026-11-28]`.
- Une erreur de proportion ou de placement, surtout sur le visage, ne se voit qu'en cours de route. Le dessin finit abandonné. Cas réel : Grégory a abandonné un dessin pour « un problème de proportion » et de « positionnement des éléments, notamment du visage » `[dit 2026-11-28]`.
- Ils renoncent aux modèles qui leur plaisent mais qui ont l'air trop difficiles `[dit 2026-11-28]`.
- Les tutos pas-à-pas aident (« bien plus facile à suivre »), mais ils n'existent que pour les dessins choisis par leurs auteurs `[dit 2026-11-28]`.

**Pourquoi ça arrive** : les non-artistes font des erreurs systématiques de taille et de placement quand ils copient directement, en particulier sur la position des yeux dans le visage. Les méthodes enseignées répondent toutes à ce problème par la même chose : du global au local, un échafaudage avant le contour, des repères et des rapports simples, des vérifications `[source : 02-recherche.md, recherche 2]`.

**Ce qui existe ne règle pas ce cas** :
- Au moins 8 applis transforment une image en tuto pas à pas. Elles visent les photos, les convertissent en croquis par IA générative, et leurs étapes dérivent d'une image à l'autre `[source : 02-recherche.md, recherche 1]`.
- Aucune source ne montre un produit qui retrouve la construction cachée sous le trait d'une **case de manga** et qui reste fidèle à cette case. C'est vérifié en recherche, pas en main : le test des concurrents par Grégory n'est pas encore rapporté.

**Preuves sur le besoin** : un seul cas, celui de Grégory. Que d'autres amateurs vivent la même chose (H1), et qu'ils veulent un pas-à-pas pour *leur* case plutôt que pour un personnage dans une pose type (H2), reste **non prouvé**.

**But du produit** `[dit 2026-11-28]` : faire **réussir chaque modèle choisi**, pas apprendre à dessiner sans modèle. Donc un guidage maximal, sans retrait progressif.

---

## 2. Appétit

- `[dit 2026-11-28]` : un produit public, avec un appétit de « plus de 2 mois ».
- **Proposition à valider par Grégory** `[hypothèse]` : **12 semaines calendaires**, plafond ferme. Si la V1 n'est pas sortie au bout des 12 semaines, on ne prolonge pas : on coupe ou on refaçonne. Le nombre d'heures par semaine n'a pas été dit, il est à préciser. Ça change ce qui tient dedans.
- **Ce que couvre l'appétit** : une **bêta publique gratuite**, sur le web, qui produit un pas-à-pas de qualité « Goku » pour une case en noir et blanc et un personnage. Le paiement, les stores et l'iPhone n'y sont pas (voir no-gos). Ils reviennent quand les conditions sont réunies.

**Jalons proposés à l'intérieur de l'appétit** `[hypothèse]` :

| Semaines | Ce qui doit marcher à la fin | Disjoncteur |
|---|---|---|
| 1-2 | Sur le téléphone de Grégory (Android Vivo), dans le navigateur : import de la case Goku, pose des repères au doigt, calcul des couches. Le résultat reproduit les étapes 01 à 04 et 08 à 13 de la page de référence. | Si les repères posés au doigt sont trop imprécis (seuil : 0,5 cm d'écart moyen avec l'étalon de la recherche 5) ou si la pose prend plus de 2 minutes, on refaçonne avant d'aller plus loin (voir piège 1). |
| 3-6 | Le parcours complet sur une case quelconque : import, recadrage, masquage du texte, repères, génération des étapes, lecteur d'étapes. | — |
| 7-9 | Robustesse sur un jeu de 15 à 20 cases variées (trames, cases chargées recadrées, photos de pages), plus les étapes de volume si elles tiennent (piège 2). | Si les étapes de volume ne sont pas fiables à la semaine 9, elles sortent de la V1. |
| 10-12 | Bêta publique gratuite, conditions d'utilisation, 5 à 10 testeurs suivis, mesure de l'étape où ils décrochent. | — |

---

## 3. Solution (à gros traits)

### Le principe

La recherche a séparé ce qui se **calcule** de ce qui demande de **l'intelligence** `[source : test-goku/README.md ; 02-recherche.md, recherches 4 et 5]` :
- **Se calcule à partir de l'image, sans IA générative et sans rien inventer** : les couches du dessin (formes principales, trait, aplats noirs, hachures) et, une fois les repères posés, toute la géométrie (cadre, tiers, coordonnées en cm, aplombs, rapports, contrôles). Sur Goku, la recomposition finale redonne l'original moins le texte.
- **Demande de l'intelligence** : placer une dizaine de repères du corps. Les détecteurs de pose du commerce se trompent de 4,5 à 6 cm sur une case de manga. Une IA en ligne qui mesure en boucle réussit (0,34 cm), mais elle coûte, et elle envoie l'image hors du téléphone `[source : 02-recherche.md, recherche 5]`.

**Choix du pitch** : l'utilisateur **pose lui-même les repères** (option (a) de la recherche 5, hypothèse H17), et tout le reste est calculé **sur le téléphone**. **L'image ne quitte jamais l'appareil.** Ce choix est le moins cher (0 € par case), le plus prudent juridiquement (architecture E de la recherche 3) et le seul qui marche sur tous les téléphones. Il dépend de H17, **non testée** : Grégory a choisi de passer au pitch sans faire ce test `[dit 2026-11-28]`. Il devient donc le premier jalon (semaines 1-2), avec un disjoncteur.

### Le parcours

1. **Importer une case** : capture d'écran, image du web, ou photo d'une page papier. Pour une photo, l'utilisateur touche les 4 coins de la case pour la redresser.
2. **Cadrer** : il recadre sur le personnage qu'il veut dessiner et choisit sa feuille (A4 ou A5, portrait ou paysage). L'appli calcule le cadre en cm, comme le 18 × 27,5 cm de Goku.
3. **Nettoyer** : le texte et les bulles sont détectés et grisés automatiquement. Un pinceau « à omettre » corrige l'oubli ou l'excès (onomatopées, décor, autre personnage).
4. **Poser les repères** : l'appli demande les points un par un, avec un petit schéma du point attendu et une loupe sous le doigt. Pour Goku, ce sont les repères A à K : nez, menton, oreille, base du cou, épaules, coude, poignet, poings, ceinture. Le visage est pré-rempli quand le détecteur anime le trouve (visages presque de face). Un point caché ou hors de la case peut être sauté.
5. **Recevoir le pas-à-pas**, sur le modèle de la page de référence :
   - **00 Préparer** : matériel et cadre sur la feuille.
   - **01 Cadre et tiers**, **02 Grandes masses et axes**, **03 Repères en cm**, **04 Contrôle n° 1**.
   - **05-06 Volumes** (crâne, croix du visage, cylindres, boîtes) **et 07 Contrôle n° 2**, si le piège 2 est levé.
   - **08 Formes principales**, **09 Visage**, **10 Trait complet**, **11 Aplats noirs**, **12 Hachures et effets**, **13 Gommer et contrôle final**.
   - Pour chaque étape : une image cumulative côté modèle et une côté feuille (gris = fait, rouge = maintenant, bleu = à vérifier), une consigne courte, le crayon conseillé (2H, HB, B-2B, 4B-6B) et les mesures en cm. Les consignes viennent de **gabarits remplis avec les mesures de la case** ; il n'y a pas de LLM dans la V1.
6. **Dessiner** : un lecteur plein écran, une étape à la fois. On peut zoomer, l'écran reste allumé, et un bouton alterne la vue étape et l'original. Les contrôles disent quoi mesurer à la règle et quelle valeur trouver (par exemple : le menton est à 11,5 cm du haut et à 7,8 cm du bord gauche).
7. **Terminer** : on compare à l'original. Une question facultative demande à quelle étape ça a décroché. Elle est envoyée sans l'image et sert à valider H5, H6 et H13.

Les cases et les pas-à-pas restent **sur le téléphone** : un historique local, pas de compte, pas de serveur d'images.

### Plateforme `[hypothèse]`

- **Une appli web installable (PWA)**, Android d'abord, sur le navigateur du téléphone de Grégory (Android Vivo, pas d'iPhone). Le calcul tourne dans le navigateur : OpenCV.js (environ 8 Mo de WebAssembly, à une vitesse proche du natif), et ONNX Runtime Web pour les petits détecteurs (texte, visage anime). Le service worker met l'appli en cache.
- **Pourquoi pas une appli native dès la V1** :
  - Le portage OpenCV pour React Native le plus récent se dit lui-même à un stade précoce, sans toutes les fonctions d'OpenCV [source](https://lukaszkurantdev.github.io/react-native-fast-opencv).
  - Une PWA reste dans la stack React et TypeScript de Grégory.
  - Hors des stores, elle évite aussi les retraits sur plainte de droit d'auteur décrits en recherche 3, §5.
- **Ce que ça coûte plus tard** : sur Google Play, une PWA emballée (Trusted Web Activity) qui vend un abonnement doit passer par Google Play Billing [source](https://developer.chrome.com/docs/android/trusted-web-activity/receive-payments-play-billing). Sur iPhone dans l'UE, une PWA s'ouvre dans un onglet du navigateur `[source : 02-recherche.md]`.

### Modèle économique (hors appétit, pour vérifier que la V1 ne ferme pas la porte)

- Le coût variable par case est nul dans cette architecture `[source : 02-recherche.md, recherche 4]`.
- **Repères de prix chez les applis de dessin** : DrawBuddy de 39,99 à 69,99 $ par an [source](https://apps.apple.com/app/id6445878162) ; Sketchar de 34,99 à 69,99 $ par an [source](https://apps.apple.com/us/app/sketchar-learn-how-to-draw-it/id1221482822?uo=2) ; Sketch Steps jusqu'à 79,99 $ par an `[source : 02-recherche.md]`.
- Piste `[hypothèse]` : quelques cases gratuites, puis un abonnement autour de 3,99 € par mois. Paiement web par Stripe (1,5 % + 0,25 € par carte européenne standard) tant qu'on reste hors des stores.

---

## 4. Pièges

| # | Piège | Pourquoi ça peut faire exploser l'appétit | Comment on l'évite |
|---|---|---|---|
| 1 | **La pose des repères (H17)** est trop pénible, ou trop imprécise sur un petit écran. | Toute la justesse du pas-à-pas en dépend. Pas de plan B gratuit : les détecteurs du commerce échouent (recherche 5). | C'est le **premier jalon** (semaines 1-2), mesuré sur les 3 cases d'exemple contre l'étalon de la recherche 5. Leviers dans l'ordre : loupe et zoom ; un schéma du point attendu ; moins de points (garder ceux qui servent aux contrôles) ; pré-remplissage par les détecteurs, que l'utilisateur corrige. Si ça ne suffit pas, **on refaçonne** : l'option (b) de la recherche 5 revient, avec ses coûts et son risque juridique. On ne la bricole pas en cours de cycle. |
| 2 | **Les étapes de volume** (crâne, cylindres, boîtes) ne se déduisent pas des repères. Sur Goku, elles ont été placées à la main, puis corrigées après vérification (`test-goku/README.md`). | C'est la partie « intelligente » restante. Des règles fragiles peuvent dévorer les semaines 7 à 9. | `[hypothèse]` Le cercle du crâne se calcule à partir du nez, du menton et de l'oreille ; l'épaisseur d'un membre se mesure sur le masque d'encre, le long du segment entre deux repères. **Disjoncteur à la semaine 9** : si ce n'est pas fiable, les étapes 05 à 07 sortent de la V1. Il reste la couche 2D (masses, repères, contrôles), que la recherche 2 désigne comme la couche mesurable de la justesse. |
| 3 | **Des cases qui ne ressemblent pas à Goku** : trames (points), gris, photos mal éclairées, scans bruités. | Le seuillage à 128 et l'ouverture morphologique ont été réglés sur une case propre. Sur une trame, les points deviennent de fausses « hachures ». | Repérer les zones de trame comme une texture et les rendre comme une zone à ombrer au crayon, pas comme des points à copier. La séparation trait-trames est un problème étudié (filtres LoG, Ito et al. 2015) [source](https://diglib.eg.org/handle/10.2312/egsh.20151018.073-076). Seuil adaptatif pour les photos. Jeu de 15 à 20 cases de test fixé dès la semaine 3. |
| 4 | **Les cases à plusieurs personnages** (Itachi et Sasuke, le Kamehameha père-fils). | Les silhouettes se chevauchent ; les masses et les repères d'un seul personnage deviennent ambigus. | V1 : **un personnage par pas-à-pas**. Le reste est soit omis au pinceau, soit rendu en « trait complet » sans construction, comme les lignes de vitesse de Goku. |
| 5 | **Performance sur un téléphone moyen** : OpenCV.js (~8 Mo) plus les modèles ONNX, une image de ~1 200 × 1 900 px. | Un premier chargement long ou des calculs de plusieurs dizaines de secondes tuent le parcours. | Mesurer dès les semaines 1-2 sur le Vivo. Réduire l'image avant calcul, travailler dans un web worker, mettre en cache. Les durées réelles sont `[hypothèse]` tant qu'elles ne sont pas mesurées. |
| 6 | **Les consignes sans LLM** sonnent génériques. | La tentation d'ajouter un LLM ramène le coût, la conservation des données et la question des mineurs (H15). | Des gabarits par type d'étape, remplis avec les mesures de la case (« le menton est à 11,5 cm du haut ») : c'est ce qui rend la page Goku utile. Le LLM est un no-go de la V1. |
| 7 | **Droit d'auteur et image du produit.** | Une plainte ou une communication maladroite peut tout arrêter. | Aucune case de manga dans l'appli, le site, les captures ou la pub : des dessins originaux ou du domaine public. Rien n'est hébergé. Les conditions d'utilisation demandent une source licite et un usage privé. Avocat en propriété intellectuelle **avant** le lancement payant (H14). |
| 8 | **Le besoin n'est prouvé que par Grégory** (H1, H2). | 12 semaines pour un produit que personne d'autre ne veut. | Les 5 questions d'entretien de `01-probleme.md` sont à poser **pendant les semaines 1 à 4**, en parallèle du code. Si la majorité des personnes interrogées ne se reconnaît pas dans le problème, on arrête ou on refaçonne avant la semaine 6. |
| 9 | **Le public compte des mineurs.** | Les règles de Google Play pour les familles et les conditions des fournisseurs d'IA (H15) changent ce qu'on a le droit de faire. | La V1 ne collecte aucune donnée personnelle, n'affiche pas de pub et n'appelle pas d'IA tierce. La question revient avec les stores ou les comptes. |

---

## 5. No-gos

| No-go de la V1 | Pourquoi | Condition qui le ferait revenir |
|---|---|---|
| **Placement automatique des repères par une IA en ligne** (option (b) de la recherche 5) | Coût estimé à 0,05-0,25 $ par case, image envoyée hors du téléphone, conservation chez les fournisseurs (H14, H15) | Le jalon des semaines 1-2 montre que la pose manuelle ne tient pas (piège 1), **et** un fournisseur accepte la conservation zéro et un public mineur, **et** l'avocat valide le traitement transitoire (architecture D). |
| **Un modèle de repères dédié au manga** (option (d)) | Il faut des données annotées et sous licence ; hors appétit | Assez d'utilisateurs pour annoter (repères posés, avec consentement) et une source de données dont la licence est vérifiée. |
| **IA de vision sur le téléphone** (option (c)) | Seulement sur des téléphones récents, qualité inconnue | Un test sur les 3 cases montre qu'elle place les repères à moins de 1 cm de l'étalon, sur un téléphone de milieu de gamme. |
| **Images générées et vidéo** | Coût de 0,09 à 0,31 $ par case et dérive des étapes (recherches 1 et 4) ; la recherche 2 privilégie des images fixes cumulatives | Les testeurs demandent le geste lui-même, pas seulement l'étape ; dans ce cas, d'abord une animation du tracé calculé, jamais une génération. |
| **Paiement et abonnement** | L'avocat doit passer avant un lancement payant (H14) ; le besoin n'est pas encore prouvé (H1, H2) | L'avocat valide l'architecture **et** la bêta montre de l'usage répété : des testeurs qui terminent plus d'une case. |
| **Publication sur Google Play, App Store, iPhone natif** | Revue sur la propriété intellectuelle, Play Billing obligatoire, Grégory n'a pas d'iPhone pour tester | Le paiement revient (ligne précédente) et la fiche du store peut se faire sans aucune case de manga. |
| **Galerie, partage, communauté** | Hébergement, modération, DSA ; redistribution possible des cases (recherche 3, §4) | Une demande forte des testeurs, limitée aux photos de **leurs** dessins, avec signalement et retrait. |
| **Catalogue de cases proposées par l'appli** | Reproduction et mise à disposition d'œuvres protégées (architecture B) | Une licence ou un partenariat avec un auteur ou un éditeur (architecture F). |
| **Plusieurs personnages dans le même pas-à-pas** | Masses et repères ambigus (piège 4) | Le parcours à un personnage tient sur le jeu de test, et les testeurs le demandent. |
| **Images en couleur, captures d'anime** | Les couches sont calculées pour du noir et blanc | Les testeurs importent surtout ce type d'image ; on teste alors une conversion en valeurs. |
| **Vérification automatique de la feuille par photo** (comme Sketchwise) | Hors appétit ; les contrôles à la règle suffisent à tester H13 | Les testeurs décrochent faute de savoir vérifier seuls (H6). |
| **Retrait progressif du guidage, parcours d'apprentissage** | Contraire au but : réussir chaque modèle, pas devenir autonome `[dit 2026-11-28]` | Grégory change de but produit. |
| **Explications par LLM** | Coût, conservation des données, mineurs (H15) ; les gabarits suffisent pour la V1 | Les testeurs ne comprennent pas les consignes, **et** un fournisseur compatible existe, ou un LLM sur le téléphone qui n'a besoin que des mesures. |

---

## Rapport du critique

Sous-agent qui n'a lu que `03-pitch.md` et `registre.md`, le 2026-11-28. Rapport collé tel quel.

## Hypothèses non prouvées

1. **Toute la V1 repose sur H17 (l'utilisateur pose lui-même les repères), et elle n'a jamais été testée.**
   Cas concret : le registre classe H17 « Ouverte, prioritaire — Non testée », et le pitch dit que Grégory a choisi de passer au pitch sans faire ce test. Si H17 tombe, le plan B est l'option (b). Or ses conditions de retour (un fournisseur sans conservation des données, qui accepte les mineurs, plus l'accord d'un avocat) ne dépendent pas de l'équipe. Elles ne seront donc pas réunies en cours de cycle.

2. **Le jalon des semaines 1-2 ne teste pas H17 sur un vrai utilisateur.**
   Cas concret : la mesure se fait « sur le téléphone de Grégory ». Or c'est lui qui a fait la page de référence et qui connaît déjà les repères A à K de Goku. H17 dit « l'utilisateur accepte… et les place assez justement ». Un amateur qui ne connaît pas les méthodes de construction n'est pas mesuré avant les testeurs des semaines 10-12.

3. **Personne n'a encore validé la sortie de référence en dessinant avec.**
   Cas concret : H5 est « Ouverte — Pas-à-pas Goku produit ; dessin non réalisé ». La page est jugée « excellente » et sert de cible à toute la V1, mais aucun dessin n'a été fait en la suivant, pas même par Grégory.

4. **Le besoin n'est prouvé par personne d'autre que Grégory, et le pitch engage du code avant de le vérifier.**
   Cas concret : pour H1 et H2, le registre note « Aucun entretien fait ». Le piège 8 prévoit les entretiens pendant les semaines 1 à 4, avec un arrêt possible « avant la semaine 6 » si « la majorité » ne se reconnaît pas dans le problème. Le nombre de personnes à interroger n'est pas fixé. Avec 3 entretiens, 2 réponses négatives suffiraient à tout arrêter, ou 2 réponses positives à tout justifier.

5. **La détection automatique du texte et des bulles, et celle des visages anime, ne figurent dans aucune hypothèse du registre et n'ont pas été testées.**
   Cas concret : l'étape 3 (Nettoyer) dit que le texte est « détecté et grisé automatiquement ». L'étape 4 pré-remplit le visage « quand le détecteur anime le trouve ». Aucune ligne de H1 à H17 ne porte sur ces détecteurs, et aucune source n'est citée sur leur précision sur une case de manga.

6. **H4 (« confirmée par conception ») ne s'appuie que sur une case propre.**
   Cas concret : la recomposition fidèle a été vérifiée sur Goku seul. Le piège 3 reconnaît que le seuil à 128 et l'ouverture morphologique ont été réglés sur cette case, et que sur une trame les points deviennent de fausses hachures. Sur une case tramée, H4 n'est donc pas confirmée.

7. **Rien ne montre que des gabarits sans LLM produiront des consignes de qualité « Goku ».**
   Cas concret : la page Goku a été rédigée à la main. Le piège 6 affirme que les gabarits remplis avec les mesures sont « ce qui rend la page Goku utile », sans aucune page générée par gabarit pour comparer.

8. **Le calcul des volumes repose sur des règles inventées.**
   Cas concret : le piège 2 suppose que le cercle du crâne se déduit du nez, du menton et de l'oreille. Or sur Goku, ces volumes ont été placés à la main puis corrigés. Aucune règle n'a été essayée.

9. **Les performances sur téléphone ne sont pas mesurées.**
   Cas concret : le pitch annonce « une vitesse proche du natif » pour OpenCV.js sans source, avec ~8 Mo à charger plus les modèles ONNX, pour une image d'environ 1 200 × 1 900 px. Le piège 5 qualifie lui-même ces durées de `[hypothèse]`.

10. **« Ce qui existe ne règle pas ce cas » est affirmé alors que personne n'a essayé les concurrents.**
   Cas concret : H10 est « Partiellement infirmée », et le créneau « case de manga + construction fidèle » n'a « pas été testé en main ». Le pitch admet aussi que le test des concurrents par Grégory n'est pas rapporté.

11. **Le lancement d'une bêta publique se fait sans réponse sur le plan juridique.**
   Cas concret : H9/H14 est « Ouverte, à valider par un avocat », et l'avocat n'est prévu qu'« avant le lancement payant ». La bêta publique gratuite des semaines 10-12 diffuse donc l'outil d'analyse de cases protégées sans cet avis.

## Contradictions

1. **Le nombre de cases mesurées contre l'étalon ne concorde pas.**
   Cas concret : le piège 1 mesure la pose des repères « sur les 3 cases d'exemple contre l'étalon de la recherche 5 ». Le registre (H3) indique un étalon sur un seul cas : « 11 repères sur 11 sous 1 cm (1 cas) ».

2. **Le disjoncteur de durée tolère l'échec de l'hypothèse qu'il doit tester.**
   Cas concret : H17 suppose une pose en 30 à 60 s. Le disjoncteur ne se déclenche qu'au-delà de 2 minutes. Une pose de 1 min 50 s, soit presque le double du haut de la fourchette, passe le jalon alors que H17 est fausse.

3. **Les seuils de précision changent d'une option à l'autre, sans raison donnée.**
   Cas concret : la pose manuelle doit tenir 0,5 cm d'écart moyen (jalon 1-2). L'IA sur téléphone, option (c), revient dès qu'elle fait mieux que 1 cm. L'étalon H3 est exprimé « sous 1 cm ». Le pitch ne dit pas pourquoi ces seuils diffèrent.

4. **La solution demande à l'utilisateur la compétence que le problème dit qu'il n'a pas.**
   Cas concret : la cible est un amateur « sans connaître les méthodes de construction », qui se trompe sur les proportions et le placement. Le parcours lui demande pourtant de situer la base du cou, les épaules, le coude et la ceinture. Ce sont des points d'anatomie souvent cachés par un vêtement ou une pose.

5. **Le calcul du crâne dépend d'un point que l'utilisateur a le droit de sauter.**
   Cas concret : l'étape 4 autorise à sauter un point « caché ou hors de la case ». Le piège 2 calcule le cercle du crâne à partir de l'oreille, qui est souvent cachée par les cheveux en manga. Le pitch ne dit pas ce qui se passe quand l'oreille manque.

6. **La V1 doit être « l'équivalent » de la page Goku, mais peut perdre les étapes de volume.**
   Cas concret : la référence compte 13 étapes, dont les étapes 05 à 07 (volumes et contrôle n° 2). Le jalon 1-2 ne reproduit déjà que 01-04 et 08-13. Le disjoncteur de la semaine 9 peut retirer 05 à 07 pour de bon. Le pitch dit aussi que les méthodes enseignées passent toutes par « un échafaudage avant le contour ».

7. **« Le seul qui marche sur tous les téléphones » contredit le reste du pitch.**
   Cas concret : l'iPhone n'est pas testé (Grégory n'en a pas), une PWA sur iPhone dans l'UE s'ouvre dans un onglet, et le piège 5 reconnaît que les performances sur un téléphone moyen sont inconnues.

8. **« Pas de serveur » et « aucune donnée collectée » ne collent pas avec la mesure du décrochage.**
   Cas concret : l'étape 7 envoie une réponse (l'étape où ça a décroché), et les semaines 10-12 prévoient de « mesurer l'étape où ils décrochent » chez 5 à 10 testeurs. Il faut donc un point de collecte, côté serveur, pour un public qui compte des mineurs. Le pitch affirme pourtant « pas de serveur » et « aucune donnée personnelle ».

9. **Le tableau des jalons et le piège 8 se contredisent sur le disjoncteur des semaines 3-6.**
   Cas concret : le tableau met « — » dans la colonne disjoncteur des semaines 3-6. Le piège 8 place justement dans cette période un arrêt possible (avant la semaine 6) si les entretiens sont négatifs.

10. **Le registre juge la V1 faisable seul alors que l'appétit n'est pas chiffré.**
   Cas concret : H11 est « Plausible », mais le pitch dit que le nombre d'heures par semaine « n'a pas été dit » et que « ça change ce qui tient dedans ».

## Ce qui ne tient pas dans l'appétit

1. **L'appétit n'est pas fixé.**
   Cas concret : Grégory a dit « plus de 2 mois », ce qui est un minimum et non un plafond. Les « 12 semaines, plafond ferme » sont une `[hypothèse]` du pitch, sans nombre d'heures par semaine. Douze semaines à 5 h ou à 35 h ne contiennent pas le même produit.

2. **Le premier jalon demande presque toute la base technique en deux semaines.**
   Cas concret : pour obtenir le résultat du disjoncteur des semaines 1-2, il faut une PWA qui tourne sur le Vivo, OpenCV.js et ONNX dans un web worker, l'import, la pose au doigt avec loupe, le calcul des couches, la génération des étapes 01-04 et 08-13, la mesure de précision sur 3 cases et la mesure des performances. Les entretiens commencent en même temps.

3. **Les semaines 3-6 empilent plusieurs sous-projets.**
   Cas concret : redressement en perspective par 4 coins, choix de la feuille avec calcul de l'échelle en cm, détection du texte par ONNX plus pinceau de correction, pose guidée avec un schéma par point, gabarits de consignes pour 13 types d'étapes, et lecteur plein écran avec zoom, écran toujours allumé et bascule vers l'original. Les entretiens se poursuivent jusqu'à la semaine 4.

4. **La séparation trait/trame est un sujet de recherche, et rien n'est prévu si elle échoue.**
   Cas concret : le piège 3 cite un article de recherche (Ito et al. 2015) pour séparer trait et trames. Cette séparation, les seuils adaptatifs pour les photos et les règles de volume tombent tous dans les semaines 7-9. Seul le disjoncteur des volumes permet de couper. Si les trames ou les photos ne marchent pas à la semaine 9, le pitch ne dit pas quoi retirer.

5. **Trois semaines ne suffisent pas à suivre 5 à 10 testeurs sur un dessin complet.**
   Cas concret : les semaines 10-12 regroupent le recrutement, les conditions d'utilisation, la mise en ligne et le suivi. Reproduire une case en 13 étapes prend plusieurs heures à chaque testeur. La condition de retour du paiement (des testeurs qui terminent « plus d'une case ») ne peut pas apparaître dans cette fenêtre.

6. **Un échec au premier jalon fait sortir de l'appétit.**
   Cas concret : si le jalon des semaines 1-2 échoue, le pitch « refaçonne » vers l'option (b). Celle-ci attend un avocat, un fournisseur sans conservation des données qui accepte les mineurs, et l'architecture D. Rien de cela ne se règle dans les 10 semaines restantes. Le pitch n'a donc pas de version réduite qui tienne dans l'appétit.

**REFAÇONNER** : le pitch engage 12 semaines, sur un nombre d'heures inconnu, alors que les trois hypothèses dont il dépend ne sont pas testées : la pose des repères (H17), le résultat avec la page de référence (H5) et le besoin des autres amateurs (H1/H2), et il n'existe aucune version réduite qui tienne dans l'appétit si la première tombe.

---

## Décision `[dit 2026-11-28]`

**CONTINUER, tel quel.** Grégory passe aux specs avec ce pitch, malgré le verdict REFAÇONNER du critique.

Les points ouverts que les specs devront porter comme hypothèses et non comme faits :
- H17 (pose des repères) ;
- H5 (le dessin avec la page Goku) ;
- H1/H2 (besoin d'autres amateurs) ;
- H14 (avocat) ;
- l'appétit : 12 semaines proposées, nombre d'heures par semaine non précisé.
