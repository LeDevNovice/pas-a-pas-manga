# 02 — Recherche ciblée

Légende : `[dit]` = Grégory l'a dit (avec la date) · `[source]` = lien ou document · `[hypothèse]` = à vérifier.

## Recherche 1 — Ce qui existe déjà (H10), et ce que ça dit de H2, H3, H4

- **Date** : 2026-11-28.
- **Question** `[dit 2026-11-28]` : qu'est-ce qui existe, avec quels points forts, quels points faibles et quels manques ? Que valent ces solutions sur la forme et sur le fond ?
- **Méthode** : recherche web (stores, Product Hunt, sites produits, articles de recherche arXiv).
- **Limite importante** : aucun produit n'a été testé en main. Les forces et faiblesses des applis viennent de leurs descriptions (donc de leur marketing) et des rares retours publics. Pour les articles de recherche, les chiffres sont auto-déclarés par les auteurs. Le vrai verdict sur la qualité passe par le test proposé en fin de document.

### Le paysage, en quatre familles

#### A. Catalogues de tutos faits par des humains

Ce que Grégory utilise déjà, et ce qu'il juge limité par le catalogue.

| Exemple | Forme | Fond | Limite |
|---|---|---|---|
| Sites de tutos (easydrawingguides, sketchok…) | Images numérotées, souvent avec une vidéo | sketchok sépare les lignes de construction (gris), le trait déjà posé (noir) et l'étape en cours (rouge), jusqu'à 30 étapes et plus pour un Goku Super Saiyan. [source](https://sketchok.com/anime/dragon-ball/how-to-draw-goku-in-super-saiyan-master-the-power-of-art) | Une pose canonique du personnage, jamais *la* case choisie. |
| Applis « how to draw anime » (iOS/Android) | Images ou vidéos pas à pas | Variable, souvent sans auteur identifié | Catalogue fermé. Plusieurs affichent un avertissement sur le droit d'auteur des personnages. [source](https://apps.apple.com/us/app/id6474788449) |
| ShadowDraw, Inkwell | Leçons guidées, entraînement quotidien | ShadowDraw annonce plus de 1 500 leçons dessinées à la main par de vrais artistes. [source](https://apps.apple.com/app/id1223507083) | Pas d'import d'une image à soi pour en tirer une leçon. |

**Ce que ça dit de H2.** Pour les personnages très populaires (Goku, Gohan), des tutos existent déjà, mais pour une pose type. Le manque que décrit Grégory concerne une case précise, avec sa pose, son cadrage et ses noirs, plus qu'un personnage. `[hypothèse]` à confirmer en entretien : un tuto du personnage dans une autre pose suffirait-il ?

#### B. Calque et projection (AR, superposition)

| Exemple | Forme | Fond | Limite |
|---|---|---|---|
| Da Vinci Eye | Projection AR de l'image sur le papier, mode « step-by-step » | Le pas-à-pas découpe l'image en zones de valeur ou de couleur, pas en construction. [source](https://www.pressreader.com/australia/techlife-australia/20180301/282948155664133) [source](https://tapsmart.com/apps/da-vinci-eye-tips) | On décalque : on obtient un dessin juste, mais on n'apprend pas à poser des proportions. |
| Modes calque de DrawAI, Sketch Steps, Sketchwise | Superposition caméra | Précision par décalque | Même limite. |

**Pertinence** : ça règle le symptôme (proportions fausses) sans régler la cause (pas de méthode de construction). Ça reste une alternative à présenter en entretien : certains utilisateurs veulent peut-être juste réussir le dessin, pas apprendre.

#### C. Applis d'IA « une image → un tuto pas à pas » (la famille la plus proche de l'idée)

| Produit | Ce qu'il annonce | Forme | Ce qu'on sait du fond | Manga ? |
|---|---|---|---|---|
| **Sketchwise** (iOS + Android, 31 langues) | Une photo devient une leçon par étapes, à dessiner sur papier, avec un retour de l'IA et un rapport noté. [source](https://sketchwise.app/) | Une image guide par étape (4 étapes dans l'exemple), mode calque, photo de la feuille pour un retour | Commence par des formes simples. Le nombre d'étapes et la présence de lignes de construction pour chaque leçon ne sont pas précisés. | Le style « manga » figure dans la liste ; rien ne dit qu'une *case* de manga est prise en charge en entrée. |
| **Sketch Steps: AI Loomis Draw** (iOS) | Une photo de portrait devient un guide de construction, des formes simples au dessin ombré. [source](https://apps.apple.com/app/id6763632360) | Étapes successives, zoom pour vérifier les proportions | Méthode Loomis (construction de la tête), mais pour des photos de portraits. 4,1/5 sur 161 notes. Génération payante : abonnement jusqu'à 79,99 $/an ou pièces. | Rien ne dit qu'il accepte un dessin anime. |
| **Rest of the Owl** | Toute image devient 5 croquis au crayon, des formes de base au dessin détaillé. [source](https://www.producthunt.com/products/rest-of-the-owl) | 5 étapes fixes | Lancé en août 2025, peu d'écho (15 votes). | Non mentionné. |
| **Sketch Tutor** | Une photo devient un tuto de portrait par étapes. [source](https://www.producthunt.com/p/sketch-tutor-image-to-sketch-tutorial/sketch-tutor) | Étapes, règle et repères | Optimisé pour les portraits, selon son créateur. Aucun retour d'utilisateur visible. | Non. |
| **DrawAI**, **ArtifyAI**, **ARTINT** | Une photo devient un tuto par étapes ; DrawAI y ajoute la projection AR. [source](https://apps.apple.com/app/id6755973252) [source](https://mwm.ai/apps/artifyai/6756684175) [source](https://www.producthunt.com/products/artint/reviews) | Étapes en images | Rien de documenté au-delà du marketing. | Non mentionné. |
| **LlamaGen « Step-by-Step Drawing Generator »** (web) | Le sujet ou une image de référence devient une leçon de 4, 6 ou 8 étapes cumulatives, avec choix de la méthode de construction. Il demande une image « que vous avez le droit d'utiliser ». [source](https://llamagen.ai/ja/tools/step-by-step-drawing-generator) [source](https://llamagen.ai/en-ca/tools/step-by-step-drawing-generator) | Planche d'étapes, modifiable ensuite | Il conseille lui-même de relire les proportions et l'ordre de construction avant d'utiliser le tuto. [source](https://llamagen.ai/tools/step-by-step-drawing-generator) | Cite les « manga features » comme sujet possible. |
| **Bricolage avec ChatGPT ou Gemini (Nano Banana)** | Un prompt qui demande une planche de N étapes cumulatives. [source](https://chatgptprompt.in/blog/chatgpt-prompts-learn-to-draw-step-by-step) [source](https://youmind.com/en-US/nano-banana-pro-prompts?id=2618) | Grille de 4 à 20 cases | Défauts connus : étape 1 trop détaillée, sujet qui change de forme d'une étape à l'autre, trop de choses dans une seule étape. | Possible, non garanti. |
| **Doodlea.day** | Une leçon par jour générée par IA | Planche d'étapes | Défaut signalé : les yeux regardent dans des directions différentes d'une étape à l'autre. [source](https://hnshowcase.com/post/49113588/doodlea-day-a-daily-step-by-step-marker-drawing-lesson) | Non. |

**Ce que montre cette famille**
- L'idée générale, une image importée qui devient un tuto pas à pas, **existe déjà, au moins dans 8 produits**. La plupart sont récents (2025-2026), et aucun ne semble dominer le marché.
- Leur cible déclarée : des **photos** (portraits, animaux, objets). Leur méthode : convertir la photo en croquis au crayon, puis découper ce croquis en étapes.
- `[hypothèse]` Cette méthode colle mal à une case de manga. L'image est déjà un trait final, avec des aplats noirs, des trames, des lignes de vitesse, du texte, et souvent plusieurs personnages. Il n'y a rien à « convertir en croquis » ; la vraie difficulté, c'est de retrouver la construction cachée sous le trait. Aucune source ne montre un produit qui le fasse explicitement.
- Le défaut le plus documenté, c'est la **fidélité** : les étapes générées par IA dérivent (forme qui change, yeux incohérents). Un pas-à-pas qui ne correspond plus à l'image de départ trahit justement la promesse « la case que J'AI choisie ».

#### D. La recherche

**D1. Génération du processus de dessin à partir d'une image finie** (le cœur technique de H3 et H4)

| Travail | Ce qu'il fait | Limites connues |
|---|---|---|
| PaintsUndo (2024) | Prend une illustration et produit une vidéo de son processus de dessin, orientée anime. [source](https://gigazine.net/gsc_news/en/20240710-paints-undo) | Va trop vite au début et manque de cohérence d'une image à l'autre, selon les auteurs de Loomis Painter. [source](https://arxiv.org/pdf/2511.17344) |
| ProcessPainter (2024) | Génère le processus de peinture par diffusion ; vise explicitement les tutoriels. [source](https://arxiv.org/html/2406.06062v2) | Limité à 8 images, avec des étapes d'aspect synthétique. [source](https://arxiv.org/pdf/2511.17344) |
| Inverse Painting (2024) | Prédit l'ordre de peinture zone par zone. | Converge souvent mal vers l'image d'entrée. [source](https://arxiv.org/html/2511.17344v2) |
| **Loomis Painter** (nov. 2025) | Reconstruit le processus pour plusieurs médiums, dont le crayon et la construction Loomis (entraîné sur 207 tutos Loomis). Code publié, pas le jeu de données. [source](https://arxiv.org/html/2511.17344v2) | Basé sur un modèle vidéo de 14 milliards de paramètres. Fait parfois bouger la tête du sujet pendant la génération. Échoue sur Loomis hors portraits. Le manga n'est pas traité. Ne montre pas le choix des outils. |
| AnimatePainter (2025), Painting Change Map (2026) | Variantes : on retire les traits de l'image finale à l'envers, ou on guide le processus par des cartes de changement. [source](https://arxiv.org/html/2503.17029v1) [source](https://arxiv.org/pdf/2610.25369) | Mêmes familles de problèmes ; modèles lourds. |

**D2. Outils pédagogiques**

| Travail | Ce qu'il fait | Ce qu'on peut en retenir |
|---|---|---|
| **SakugaFlow** (Sony CSL / Univ. Tokyo, 2025) | Pipeline en 4 étapes (croquis, encrage, couleur, finition) avec un LLM tuteur qui explique l'anatomie et la composition. [source](https://arxiv.org/html/2506.08443v1) | L'explication du *pourquoi* à chaque étape est déjà explorée en recherche. Mais SakugaFlow génère une illustration nouvelle, il ne décompose pas une image existante. |
| **ArtKrit** (2025) | Plugin Krita pour la copie de référence (« master studies ») : lignes de composition, contours simplifiés pour corriger le placement sans décalquer. [source](https://arxiv.org/html/2509.17268v1) | Les novices ne savent pas découper une référence en étapes. Des repères volontairement grossiers corrigent le placement sans pousser au décalque. Le guidage des valeurs sert moins pour le trait (line art). Étude sur 5 personnes seulement. |
| Guidage de dessin anime par diffusion (2025) | Propose des esquisses guides qui évoluent pendant que l'utilisateur dessine. [source](https://arxiv.org/html/2507.09140v1) | Ne montre pas d'étapes de construction. Les sorties dérivent de l'intention de l'utilisateur. Étude sur 7 personnes. |
| **How2Sketch** (UCL, 2017) | Génère des tutos de croquis d'objets 3D avec un échafaudage de primitives et de lignes guides. [source](https://geometry.cs.ucl.ac.uk/projects/2017/how2sketch/paper_docs/how2sketch_lowres.pdf) | Un antécédent pour la règle « construire les repères avant le trait », mais sur des objets rigides, pas des personnages. |

**D3. Briques possibles pour la construction**
- Il existe des estimateurs de pose (points clés du squelette) entraînés spécifiquement sur des personnages d'anime et de manga, avec un jeu de données de 4 000 images. [source](https://arxiv.org/abs/2108.01819) [source](https://astro.paperswithcode.com/dataset/bizarre-pose-dataset)
- `[hypothèse]` Une telle brique pourrait poser l'armature (axes, articulations) de façon fidèle à l'image, au lieu de faire *inventer* la construction par un générateur d'images. Faisabilité et qualité sur des poses extrêmes (raccourci des mains dans l'exemple 01) : non vérifiées.

### Grille forme / fond

| Critère | A. Tutos humains | B. Calque | C. Applis IA | D. Recherche |
|---|---|---|---|---|
| Image choisie par l'utilisateur | Non | Oui | Oui | Oui |
| Construction (formes, axes, proportions) | Oui, quand le tuto est bon | Non | Annoncée, fidélité non vérifiée | Loomis Painter (portraits) ; pas de manga |
| Fidélité à l'image source | Non (autre pose) | Totale | Dérive documentée | Variable, modèles lourds |
| Cases de manga en entrée (trait, aplats, trames, texte, plusieurs personnages) | Non | Oui, en décalque | Non documenté | Non traité |
| Ordre de rendu manga (encrage, noirs, trames ou hachures au crayon) | Parfois | Non | Non documenté | Non |
| Explication du « pourquoi » | Parfois (vidéo) | Non | Rare | SakugaFlow |
| Vérification de son propre dessin | Non | Superposition | Sketchwise (photo de la feuille) | ArtKrit |

## Mise à jour du registre

| # | Avant | Après | Preuve |
|---|---|---|---|
| H10 « aucune appli ne fait déjà ça assez bien » | Aucune preuve | **Partiellement infirmée.** L'idée générale existe dans au moins 8 produits. **Ouverte** sur le créneau précis : une case de manga en entrée, une construction fidèle à cette case, un rendu manga. Aucune source ne montre qu'un produit le fasse, mais l'absence de preuve n'est pas une preuve d'absence tant que ce n'est pas testé. | Famille C |
| H2 « ils veulent un pas-à-pas pour *leur* image » | Grégory seul | **Ouverte, et nuancée.** Des tutos existent pour les personnages populaires, mais dans une pose type. Il faut savoir si c'est la case précise qui compte, ou le personnage. Il existe aussi un marché d'applis « photo → tuto » ; ça montre que des créateurs y croient, pas que des utilisateurs l'adoptent. | Familles A et C |
| H3 « on peut retrouver automatiquement une construction fidèle » | Aucune preuve | **Ouverte, risque confirmé.** Faisable en recherche sur les portraits photo (Loomis), avec des défauts. Rien sur le manga. Une piste pour la fidélité : l'estimation de pose sur illustrations. | D1, D3 |
| H4 « des étapes intermédiaires fidèles, sans inventer » | Aucune preuve | **Ouverte, risque confirmé.** La dérive d'une étape à l'autre est le défaut le plus documenté, en produit comme en recherche. | C, D1 |

---

## Recherche 2 — La pédagogie du pas-à-pas (H7)

- **Date** : 2026-11-28.
- **Question** `[dit 2026-11-28]` : quelle est la meilleure façon, sur le fond et sur la forme, d'enseigner la reproduction pas à pas d'un dessin, en général et pour le manga en particulier ? La réponse doit venir de recherches approfondies, pas de ses préférences.
- **Sources** : psychologie du dessin (articles revus par des pairs), recherche en conception pédagogique (méta-analyses), recherche en interaction humain-machine sur les tutoriels, pratique des écoles d'art occidentales et de la pédagogie japonaise du manga (模写, アタリ, chaîne de production).

### 1. D'abord : il n'y a pas de méthode « unanimement plébiscitée »

Il y a plusieurs écoles, avec leurs querelles (mesure comparative contre sight-size, construction en volumes contre observation pure, grille ou pas). Elles convergent pourtant sur un petit noyau de principes, et c'est ce noyau qui peut servir de « fond » au pas-à-pas. Les points de désaccord deviennent des choix de conception, à arbitrer par des tests.

### 2. Pourquoi on rate une copie : ce que dit la psychologie du dessin

- **Quatre sources d'erreur** ont été proposées : mauvaise perception du modèle, mauvaise sélection des parties à dessiner, coordination motrice, et mauvaise perception des erreurs déjà présentes sur sa propre feuille. [source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3560385) Les données disponibles chargent surtout la perception. La motricité n'est pas une source importante d'erreurs chez l'adulte. [source](https://artplantae.com/2013/09/06/the-adult-drawing-process/)
- **Le visage en particulier** : face à un modèle, les non-artistes font des erreurs *systématiques* dans le placement relatif des éléments du visage. Ces erreurs viennent en partie des « schémas » de visage que chacun a en mémoire. [source](https://stockton.edu/social-behavioral-sciences/documents/ostrofsky2015ltm.pdf) → C'est exactement le cas que décrit Grégory (proportions et placement du visage, vus trop tard).
- **La synthèse la plus récente** (Hertzmann & Fan, 2026) : copier est difficile surtout à cause des limites de la vision périphérique et de la mémoire visuelle. On ne peut pas embrasser toute l'image ni la garder en tête, donc on transfère l'information morceau par morceau. Les copistes habiles compensent par des stratégies apprises : ils esquissent d'abord les grandes lignes puis affinent, et ils utilisent des constructions comme l'ovale avec une croix pour orienter une tête. Ces constructions accélèrent le dessin et permettent de se vérifier, mais elles peuvent aussi tirer le dessin vers le stéréotype. [source](https://cogtoolslab.github.io//pdf/hertzmann_paca_2026.pdf)

**Conséquence pour le pas-à-pas** `[hypothèse]` : ce qui manque au débutant, ce n'est pas le geste, c'est un **ordre** (du global au local) et des **points de contrôle** qui lui font voir ses erreurs pendant qu'elles se corrigent encore. Un pas-à-pas qui se contente de montrer le trait final par morceaux ne règle aucune des deux choses.

### 3. Le noyau commun aux écoles

| Principe | Écoles et sources qui convergent |
|---|---|
| **Du global au local** : l'enveloppe et les grandes masses d'abord, les détails à la fin | Hertzmann & Fan (les artistes font les contours généraux avant les détails) ; How2Sketch, dont les principes viennent de livres de dessin (Edwards, Eissen & Steur), de sites comme Draw-A-Box, d'un artiste professionnel et d'un cours suivi. [source](https://geometry.cs.ucl.ac.uk/projects/2017/how2sketch/paper_docs/how2sketch_lowres.pdf) ; pédagogie japonaise du 模写 : on place d'abord la position et les proportions générales, puis les formes, et les yeux et la bouche viennent en dernier. [source](https://www.clipstudio.net/painting/archives/158209) |
| **L'échafaudage avant les contours** : fixer les proportions et les relations entre parties avant le trait | How2Sketch, principe n° 1 [source](https://geometry.cs.ucl.ac.uk/projects/2017/how2sketch/paper_docs/how2sketch_lowres.pdf) ; mise en place par mesure comparative (block-in), où toutes les formes se calent sur un rapport hauteur/largeur [source](https://arthaywood.blogspot.com/2013/02/the-theory-and-practice-of-comparative.html) ; la アタリ japonaise (cercle et croix, puis les éléments) [source](https://www.asahi-net.or.jp/~zm5s-nkmr/hitoFiles/cao2.html) |
| **Ancrer chaque nouvel élément sur ce qui est déjà dessiné** | How2Sketch, principe n° 3 : l'ordre des étapes respecte les dépendances d'ancrage. |
| **Des rapports simples et explicites** (1/2, 1/3, 2x) et des lignes guides | How2Sketch, principe n° 4 ; 模写 : lignes qui divisent en trois sur le modèle comme sur la feuille. [source](https://www.clipstudio.net/painting/archives/158209) |
| **Vérifier sa feuille**, pas seulement dessiner | Silhouette noircie ou recul pour repérer les erreurs de proportions [source](https://clipstudio.net/how-to-draw/archives/153378) ; ArtKrit (contours grossiers pour corriger le placement sans décalquer). |

**Ce que vaut l'évidence** : How2Sketch a testé ces principes (seulement 10 participants). Pour l'appareil photo, l'erreur de l'échafaudage était **71 % plus élevée** avec le tuto basique (p < 2E-10) ; pour le mixeur, l'écart (3,5 %) n'était pas significatif. Le contexte est le dessin d'objets 3D rigides. C'est un indice solide, pas une preuve pour des personnages de manga.

### 4. Le point de réflexion central : copier une image 2D, ce n'est pas dessiner d'après nature

Les grandes méthodes de construction (Loomis, la tête en boîte, le « 立体箱十字 ») servent à **comprendre la forme en 3D**, pour dessiner sous n'importe quel angle ou de tête. Or l'utilisateur de l'appli copie une **image déjà plate**. Tout ce qu'il lui faut pour être juste existe en 2D sur l'image : positions, angles, rapports, alignements.

`[hypothèse]` Deux couches, avec deux rôles :
1. **Une couche de justesse, en 2D** : enveloppe générale, axes, repères clés (sommet du crâne, menton, ligne des yeux, épaules, mains) placés avec des rapports simples et des alignements. C'est la mise en place par mesure comparative et la アタリ du 模写. Elle répond directement à l'échec de Grégory.
2. **Une couche de compréhension, en 3D**, légère : la croix d'orientation de la tête, le volume du buste, le raccourci des mains (exemple 01). Elle explique *pourquoi* la forme est comme ça, et rend le geste plus sûr.

**Conséquence possible sur la faisabilité** `[hypothèse]` : la couche 2D peut se **calculer** directement à partir des pixels (géométrie de l'image, points clés de pose), sans faire *inventer* d'étapes par un générateur d'images. On éviterait ainsi le défaut le plus documenté chez les concurrents, la dérive. Seule la couche 3D a besoin d'interprétation. À vérifier : c'est potentiellement le pivot technique et différenciant du projet.

### 5. Le rendu manga : un ordre bien établi, à adapter au crayon

- La chaîne de production d'un manga est stable, en analogique comme en numérique : storyboard (ネーム), crayonné (下絵), encrage (ペン入れ), puis finitions (aplats noirs ベタ, trames トーン, retouches au blanc). [source](https://www.clipstudio.net/oekaki/archives/149051)
- L'encrage est l'étape où l'on fixe l'épaisseur du trait. Le crayonné peut hésiter, mais le trait encré doit être choisi une fois pour toutes. [source](https://atsoho.com/blog/manga-doujin-tsuzukanai)
- `[hypothèse]` Transposé au crayon (la pratique de Grégory) : construction très légère → trait propre → trait appuyé, en variant les épaisseurs → aplats noirs (mine grasse, B à 6B) → équivalents des trames en hachures ou en dégradés → gommage des repères. Les lignes de vitesse et les onomatopées sont des couches à part, que l'utilisateur peut choisir d'omettre.

### 6. La forme : images fixes ou vidéo ?

- **Les méta-analyses** : celle de Höffler & Leutner (2007) trouve un avantage moyen des animations sur les images fixes, nettement plus fort quand il s'agit d'apprendre un savoir-faire procédural et moteur (d = 1,06). [source](https://www.leibniz-ipn.de/en/research/publications/instructional-animation-versus-static-pictures-a-meta-analysis) Mais elle n'est pas seule : l'ensemble des trois méta-analyses montre une efficacité des animations assez limitée. Une étude de 2021 trouve que l'animation l'emporte pour apprendre les *spécificités d'un changement*, et les images fixes pour repérer des *dispositions spatiales*. [source](https://link.springer.com/content/pdf/10.1007/s11251-021-09541-w.pdf) La recommandation souvent citée : préférer une série d'images fixes, sauf raison pédagogique forte d'animer. [source](https://link.springer.com/doi/10.1007/s11251-021-09541-w)
- `[hypothèse]` Pour une copie, l'essentiel est spatial (où placer quoi), donc la base serait des **images fixes cumulatives** avec un code couleur. sketchok sépare déjà les lignes de construction (gris), le trait déjà posé (noir) et l'étape en cours (rouge). On ajouterait une **courte animation** seulement là où le *geste* compte (sens d'une courbe, direction des hachures, mèches de cheveux). La vidéo complète « en accéléré » n'est ni la meilleure pour apprendre, ni la moins chère à produire.

### 7. Le dosage : adapter le guidage au niveau

- **Effet de renversement d'expertise** : un guidage indispensable aux débutants peut nuire aux plus expérimentés. [source](https://en.wikipedia.org/wiki/Expertise_reversal_effect) Retirer progressivement les étapes d'un exemple guidé aide à passer à l'autonomie, et ce retrait marche mieux quand il s'adapte à l'apprenant que quand il est fixe. [source](https://link.springer.com/doi/10.1007/s11251-009-9107-8)
- How2Sketch le fait déjà : pour une même étape « prolonger d'1/2 », il affiche 9 lignes guides aux novices, 6 aux apprentis, 3 aux maîtres.
- `[hypothèse]` Le pas-à-pas devrait avoir **plusieurs niveaux de détail** pour une même image, et pouvoir alléger le guidage au fil des dessins.

### 8. Ce que l'évidence déconseille ou nuance

- **Dessiner à l'envers** (Betty Edwards) : très enseigné, mais aucune étude citée ne le valide. Dans une tâche de copie avec 40 participants sans formation artistique, il n'y avait pas de différence d'exactitude, et le visage était même un peu plus juste à l'endroit. [source](https://www.openstarts.units.it/server/api/core/bitstreams/71366f74-e2d2-482d-b820-4b46e3f40b33/content) → ne pas en faire une base de l'appli.
- **La grille** : efficace et reconnue pour copier une image 2D juste, mais en dépendre trop empêcherait d'apprendre un trait libre et expressif. [source](https://www.wildlifeartstore.com/is-drawing-a-grid-cheating/) Ce sont des avis de praticiens, pas des études. → à proposer comme option ou comme niveau « béquille », pas par défaut.
- **Le décalque** : il donne un dessin juste mais travaille autre chose que la copie libre. Les données de recherche comparant décalque et dessin à main levée portent sur la qualité des tracés, pas sur l'apprentissage. Rien de concluant ici.

### 9. Synthèse : une proposition de pas-à-pas à tester, et non une vérité

`[hypothèse]` Pour une case de manga choisie :
1. **Cadrer** : choisir ce qu'on dessine (quel personnage, sans le texte ni les lignes de vitesse ?).
2. **Enveloppe et grandes masses** (couche 2D) : rectangle ou enveloppe, axe principal du mouvement, rapports simples.
3. **Repères clés** (couche 2D) : tête (cercle et croix d'orientation), ligne des épaules, bassin, mains, alignements remarquables.
4. **✔ Point de contrôle** : comparer les distances et les alignements, retourner la feuille ou prendre du recul, en option une photo de la feuille superposée en contours grossiers (façon ArtKrit).
5. **Volumes légers** (couche 3D) : là où ils expliquent la forme (tête, buste, raccourci des mains).
6. **Formes intermédiaires** : silhouette des cheveux, des vêtements, des mains.
7. **✔ Point de contrôle.**
8. **Détails du visage**, placés sur la croix.
9. **Trait propre**, en variant les épaisseurs.
10. **Aplats noirs.**
11. **Trames ou hachures**, puis effets (lignes de vitesse) en option.
12. **Gommage** des repères.

**Forme** : images fixes cumulatives avec le code gris / noir / couleur de l'étape, une courte animation pour les gestes, une phrase de « pourquoi » par étape (comme le tuteur de SakugaFlow), et trois niveaux de détail.

## Mise à jour du registre (recherche 2)

| # | Avant | Après | Preuve |
|---|---|---|---|
| H7 « il existe une manière reconnue d'enseigner la reproduction pas à pas » | Aucune preuve | **Nuancée et en partie confirmée.** Il n'y a pas de méthode unique, mais un noyau commun bien établi : du global au local, l'échafaudage avant le contour, l'ancrage, des rapports simples, et la vérification. L'ordre du rendu manga est standard. Restent ouverts : la place exacte de la construction 3D dans une copie 2D, et le format (images ou vidéo). | §2 à §8 |
| H5 « un pas-à-pas commençant par la construction fait réussir Grégory » | Il le dit | **Plus plausible** : la psychologie du dessin situe les erreurs de visage dans le placement relatif, ce que l'échafaudage cible. Toujours à tester avec lui. | §2, §3 |
| **H12 (nouvelle)** « une couche de justesse 2D *calculée* depuis l'image (enveloppe, axes, repères, rapports) suffit à corriger les proportions dans une copie, sans inventer de construction » | — | **Ouverte, prioritaire.** Si elle tient, elle réduit fortement les risques H3 et H4 et devient le différenciateur face aux concurrents. | §4 |
| **H13 (nouvelle)** « les points de contrôle (vérifier les distances et les alignements) comptent autant que les étapes de dessin » | — | **Ouverte.** Appuyée par la théorie (les erreurs se voient mal sur sa propre feuille) et par ArtKrit et Sketchwise ; non testée sur des cases de manga. | §2, §3 |

---

## Recherche 3 — Le droit d'auteur (H9)

- **Date** : 2026-11-28.
- **Question** `[dit 2026-11-28]` : recherches complètes et détaillées sur le droit d'auteur, pour un produit public qui analyse des cases de manga choisies par l'utilisateur et en tire un pas-à-pas.
- **Avertissement** : ceci est une cartographie des textes, des décisions et des règles, pas un avis juridique. Les conclusions marquées `[hypothèse]` sont des déductions à faire valider par un avocat en propriété intellectuelle **avant un lancement public payant**.
- **Périmètre** : droit français et européen (le porteur et ses premiers utilisateurs sont en France), droit japonais (les ayants droit), droit américain (les stores et le marché), règles des stores et des fournisseurs d'IA.

### 1. Décomposer : qui fait quelle copie ?

Le droit d'auteur raisonne **acte par acte** et **acteur par acteur**. Il y a cinq actes distincts :

| Acte | Qui | Exemple dans l'appli |
|---|---|---|
| A1. Se procurer l'image | Utilisateur | Capture d'un manga acheté, d'un site officiel… ou d'un site de scans pirates |
| A2. Faire analyser l'image | Utilisateur → appli (et éventuellement → fournisseur d'IA) | Envoi de l'image à un serveur, ou traitement sur le téléphone |
| A3. Produire le pas-à-pas | Appli | Repères et construction (étapes 1 à 7 du prototype) ; couches qui reprennent le trait de l'original (étapes 8 à 13) |
| A4. Dessiner sur papier | Utilisateur | La copie à la main |
| A5. Partager | Utilisateur, voire appli | Publier son dessin, une galerie dans l'appli, des captures dans la fiche du store |

### 2. Ce que fait l'utilisateur pour lui-même (A1, A4) : la copie privée

- **Le texte** : l'auteur ne peut interdire « les copies ou reproductions réalisées à partir d'une source licite et strictement réservées à l'usage privé du copiste et non destinées à une utilisation collective ». Le texte prévoit des exceptions, dont les copies d'œuvres d'art destinées à être utilisées pour des fins identiques à celles de l'œuvre originale (CPI, art. L122-5, 2°). [source](https://www.artcena.fr/en/node/3168) [source](https://consultation.avocat.fr/blog/murielle-isabelle-cahen/article-39789-qu-est-ce-qu-une-copie-privee.html)
- **La source doit être licite** depuis la loi du 20 décembre 2011. [source](https://www.guichetdusavoir.org/question/voir/139303) → Une capture tirée d'un site de scans pirates ne remplit pas cette condition.
- **Dessiner une case pour s'exercer, chez soi** entre `[hypothèse]` dans la copie privée. Les fins diffèrent de celles de l'original (on ne lit pas l'histoire, on s'exerce), donc l'exclusion des œuvres d'art « à fins identiques » ne devrait pas jouer. C'est à confirmer.
- **Publier son dessin** sort de la copie privée. En droit français, il n'existe pas de régime spécial pour les créations de fans : ni l'affection du fan ni l'absence de but commercial ne sont des faits justificatifs. [source](https://consultation.avocat.fr/blog/etienne-bucher/article-2982014-fan-fictions-a-l-ere-de-l-ia-generative-la-fin-de-la-tolerance.html)
- **Au Japon**, le fan art (二次創作) vit d'une **tolérance** : les ayants droit ne l'autorisent pas officiellement mais le laissent faire. Quelques-uns publient des lignes directrices, beaucoup ne disent rien, et une large zone grise demeure. [source](https://jiii.or.jp/chizai-members/contents26/202607/202607_11.pdf) Certaines lignes directrices **interdisent justement la copie telle quelle et le décalque**, par exemple Spike Chunsoft (コピーやトレース). [source](https://news.denfaminicogamer.jp/news/2603192a) Kodansha, de son côté, interdit de fabriquer et de publier des icônes, logiciels, etc. à partir des images de ses publications, ou à partir d'illustrations faites en les modifiant, **et** de faire numériser ses publications par un tiers, même pour un usage personnel. [source](https://www.kodansha.co.jp/copyright)

### 3. Ce que fait le service (A2, A3) : le cœur du risque

**3a. Si l'image passe par un serveur, c'est le service qui copie, et la copie privée de l'utilisateur ne le couvre plus.**
- **Union européenne, arrêt VCAST (CJUE, 29 nov. 2017, C-265/16)** : un service qui enregistre dans le cloud, pour ses clients, des copies de programmes télé ne relève pas de l'exception de copie privée. La mise à disposition de ces copies doit être autorisée par les titulaires de droits. [source](https://curia.europa.eu/jcms/upload/docs/application/pdf/2017-11/cp170125fr.pdf) L'avocat général estimait que la copie dans le cloud *peut* en général relever de l'exception, mais pas le service précis de VCAST ; la Cour s'est concentrée sur ce service. [source](https://www.ivir.nl/?p=19410)
- **Japon, affaire des services de numérisation (自炊代行, Haute Cour de propriété intellectuelle, 22 oct. 2014)** : une entreprise qui numérisait des livres à la demande de ses clients est jugée « auteur de la copie » ; l'exception de copie privée (art. 30-1) ne s'applique pas, et le tribunal ordonne des dommages et intérêts et l'arrêt du service. [source](https://www.ip.courts.go.jp/app/files/hanrei_jp/579/084579_point.pdf) [source](https://www.bengo4.com/c_1015/c_17/n_2198/) Pour retenir l'entreprise comme auteur de la copie, la Cour s'est fondée sur le fait que c'était elle qui réalisait matériellement la copie. [source](https://www.thomsonreuters.co.jp/ja/westlaw-japan/pdf/column_law/20150105.pdf)
- `[hypothèse]` Un serveur qui reçoit la case, la stocke et **renvoie des images qui reprennent son trait** (étapes 8 à 13 du prototype) ressemble à ces services. Il fait lui-même des reproductions, et la copie privée de l'utilisateur ne le protège pas.

**3b. L'exception de « reproduction provisoire » est étroite.**
- Elle exige cinq conditions cumulatives, dont un acte provisoire et transitoire ou accessoire. [source](https://curia.europa.eu/jcms/jcms/p1_339659/en) Elle exige aussi qu'il n'y ait pas de « signification économique indépendante ». [source](https://legalblogs.wolterskluwer.com/copyright-blog/infopaq-ii-the-cjeu-elucidates-some-aspects-of-the-exemption-for-certain-acts-of-temporary-reproduction/) Dans Infopaq, l'impression d'un extrait n'a pas été jugée transitoire. [source](https://en.wikipedia.org/wiki/Infopaq_International_A/S_v_Danske_Dagblades_Forening)
- `[hypothèse]` Un traitement en mémoire, sans stockage, qui ne renvoie que des **données** (positions, angles, rapports) pourrait y entrer. Des images d'étapes conservées ou téléchargées, non.

**3c. Ce qui est protégé, et ce qui ne l'est pas.**
- Un acte de capture de données est une reproduction partielle **si les éléments reproduits expriment la création intellectuelle de l'auteur**. [source](https://en.wikipedia.org/wiki/Infopaq_International_A/S_v_Danske_Dagblades_Forening)
- Le droit d'auteur protège l'expression, pas l'idée : « les idées sont de libre parcours ». [source](https://www.lettredesreseaux.com/?p=6154)
- `[hypothèse]`, importante pour la conception : la **couche de repères** (cadre, tiers, points A à K, cercles, axes, cylindres, mesures en cm, contrôles) décrit la géométrie de la case sans en reprendre le trait. Elle est probablement plus proche de l'information que de l'expression. Les **couches du trait** (silhouettes, visage, trait complet, aplats, hachures) reprennent l'expression même de l'auteur.

**3d. Si une IA tierce est utilisée.**
- Les conditions de l'API Gemini interdisent de l'utiliser dans une application destinée aux moins de 18 ans **ou susceptible d'être utilisée par eux**. [source](https://ai.google.dev/terms) Une appli de dessin manga a toutes les chances d'attirer des mineurs. → Contrainte à vérifier fournisseur par fournisseur.
- En mode payant, Google conserve les requêtes et les réponses pendant une durée limitée, pour détecter les abus et répondre aux obligations légales. [source](https://ai.google.dev/gemini-api/terms-archive/terms_09_25_25) `[hypothèse]` Ça fragilise l'argument du caractère « transitoire » de la copie.
- Les plateformes d'IA font en général garantir par l'intégrateur que lui et ses utilisateurs ont les droits sur ce qu'ils envoient (Picsart, par exemple). [source](https://picsart.com/developer-guidelines/)

### 4. Si l'appli héberge et partage (A5)

- **Statut d'hébergeur (DSA, art. 6)** : pour garder l'exemption de responsabilité, il faut retirer rapidement un contenu illicite dès qu'on en a connaissance. [source](https://www.springlex.eu/fr/packages/dsa/dsa-regulation/article-6/) Il faut aussi un mécanisme de signalement facile d'accès (art. 16). [source](https://blog.avocats.deloitte.fr/le-reglement-europeen-sur-les-services-numeriques-digital-services-act-ou-dsa-est-pleinement-entre-en-vigueur/?amp=1)
- **Apple** prévient que les applis où les utilisateurs créent, téléversent ou partagent du contenu posent des problèmes particuliers, dont la contrefaçon. [source](https://developer.apple.com/app-store/review/guidelines/?language=zh-CN)
- `[hypothèse]` Une galerie publique de **cases importées** serait la pire configuration : elle redistribue les œuvres. Une galerie des **dessins des utilisateurs** relève du fan art (zone grise, §2) et ajoute de la modération et du signalement.

### 5. Les stores : le risque le plus immédiat

- **Apple, règle 5.2.1** : ne pas utiliser sans autorisation de contenus tiers protégés (marques, œuvres) dans l'appli ; l'appli doit être soumise par le titulaire des droits ou par un licencié. [source](https://developer.apple.com/forums/thread/697240)
- **Google Play** : pas d'applis qui enfreignent le droit d'auteur, ni d'applis qui incitent à l'enfreindre ; même modifié, le contenu peut rester une violation. Parmi les exemples interdits : les reproductions ou le « fan art » impossibles à distinguer de l'original. [source](https://support.google.com/googleplay/android-developer/answer/9888072)
- **En pratique**, sur une plainte de droit d'auteur en bonne et due forme, Google Play retire en général l'appli d'abord et laisse le développeur répondre ensuite. [source](https://www.fdaytalk.com/google-play-dmca-suspension/)
- → `[hypothèse]` Aucune case de manga ne doit figurer dans l'appli livrée, les captures du store, les publicités ou les exemples. On utilise des dessins originaux, ou des œuvres sous licence ou du domaine public.

### 6. États-Unis : le fair use, sans filet

- Dans l'affaire Warhol (Cour suprême, 2023), le premier facteur du fair use a joué contre l'usage, surtout parce qu'il servait un but similaire à l'original **et** qu'il était commercial. [source](https://hklaw.com/en/insights/publications/2023/06/us-supreme-court-holds-that-first-factor-of-fair-use) Ajouter une expression nouvelle n'a pas suffi. [source](https://www.wiley.law/alert-Copyright-Fair-Use-Purpose-and-Character-SCOTUS-Says-Transformation-Alone-Isnt-Enough)
- `[hypothèse]` Le but « apprendre à dessiner cette case » diffère de celui de l'original (raconter une histoire), ce qui plaiderait pour l'appli. Mais une appli payante qui redistribue le trait de l'original reste exposée. C'est un argument de défense, pas une autorisation.

### 7. Si on entraîne un modèle sur des mangas

- En France, l'exception de fouille de textes et de données à des fins commerciales (CPI, art. L122-5-3) existe, mais les titulaires de droits peuvent s'y **opposer** (opt-out), et la source doit être licite. [source](https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE16057) Des propositions de loi en discussion visent à renforcer la position des titulaires de droits. [source](https://conseil-etat.fr/site/avis-consultatifs/derniers-avis-rendus/a-l-assemblee-nationale-et-au-senat/avis-sur-une-proposition-de-loi-relative-a-l-instauration-d-une-presomption-d-exploitation-des-contenus-culturels-par-les-fournisseurs-d-intelligen)
- `[hypothèse]` Les jeux de données d'illustrations récupérées en ligne (comme celui d'estimation de pose cité en recherche 1, issu de Danbooru) doivent être vérifiés : licence, provenance, opt-out, avant tout usage commercial.

### 8. Ce que fait la concurrence

- **Les catalogues « how to draw anime »** publient des tutos de personnages protégés, avec des avertissements du type « respecte les droits, à des fins éducatives seulement ». [source](https://apps.apple.com/us/app/id6474788449) `[hypothèse]` Un avertissement ne crée pas d'exception. Leur maintien en ligne relève de la tolérance des ayants droit, pas d'un droit.
- **Les applis photo → tuto et les applis de calque** reportent la responsabilité sur l'utilisateur dans leurs conditions d'utilisation : il garantit avoir les droits sur les images qu'il importe. [source](https://docs.google.com/document/d/1jXgRSILJ2RBpga8P_f706FqEm1vTxweNs3G2aPCGLkY/export?format=pdf) LlamaGen demande une image de référence « que vous avez le droit d'utiliser ». [source](https://llamagen.ai/ja/tools/step-by-step-drawing-generator)

### 9. Grille de risque par architecture `[hypothèse — à faire valider par un avocat]`

| Architecture | Ce que fait le service | Risque |
|---|---|---|
| **A. Serveur + IA générative**, images d'étapes stockées et téléchargeables | Il reproduit et adapte la case, et il la conserve | **Élevé** (VCAST, 自炊代行, pas transitoire) |
| **B. Catalogue de cases pré-faites** par l'appli | Il reproduit et met à disposition des œuvres protégées | **Élevé**, sauf licence |
| **C. Galerie publique** de cases importées | Il communique les œuvres au public | **Élevé** |
| **D. Serveur transitoire** : l'image est analysée en mémoire, sans stockage ni journal, et **seules des données géométriques** (repères, mesures) reviennent ; les couches du trait sont composées **sur le téléphone** | Copie provisoire (à défendre) et données non protégées | **Moyen à faible** ; dépend du fournisseur d'IA (journaux, âge des utilisateurs) |
| **E. Tout sur le téléphone** : l'image ne quitte jamais l'appareil | Il fournit un outil ; c'est l'utilisateur qui copie, pour son usage privé | **Le plus faible** |
| **F. Licence ou partenariat** avec des auteurs ou des éditeurs | Contenu autorisé | Faible, mais demande de la négociation |

### 10. Conséquences pour la conception `[hypothèse]`

1. **L'image de l'utilisateur reste sur son téléphone** (architecture E). À défaut, traitement transitoire sans stockage (D). Rien n'est gardé côté serveur.
2. **Séparer deux sorties** : les **repères** (géométrie, contrôles), qui peuvent être calculés n'importe où, et les **couches du trait**, composées uniquement sur l'appareil à partir de l'image de l'utilisateur. Le prototype Goku montre que cette séparation est techniquement naturelle.
3. **Pas de galerie de cases.** Si partage il y a, ce sera la photo de la feuille de l'utilisateur, avec signalement et retrait (DSA).
4. **Aucune case de manga** dans l'appli, la fiche du store ou la publicité.
5. **Conditions d'utilisation** : l'utilisateur garantit une source licite et un usage privé ; procédure de signalement.
6. **Fournisseur d'IA** compatible avec un public mineur et sans conservation des images, ou bien des modèles qui tournent sur le téléphone.
7. **Avant tout lancement public payant**, faire valider par un avocat en propriété intellectuelle.

## Mise à jour du registre (recherche 3)

| # | Avant | Après | Preuve |
|---|---|---|---|
| H9 « analyser des cases protégées et en redistribuer des étapes est acceptable » | Aucune preuve | **Nuancée.** Telle quelle (serveur, images d'étapes, galerie, catalogue), elle est **probablement infirmée** (VCAST, 自炊代行, règles des stores). Une version **ouverte** existe : le traitement sur le téléphone, la séparation entre repères et trait, aucune case dans l'appli. | §3 à §9 |
| **H14 (nouvelle)** « si l'image ne quitte pas le téléphone, ou n'est traitée que de façon transitoire, et que seules des données géométriques sortent, l'usage reste dans la copie privée de l'utilisateur » | — | **Ouverte, à faire valider par un avocat.** Conditionne la viabilité d'un produit public. | §3, §9 |
| **H15 (nouvelle)** « il existe un fournisseur d'IA de vision dont les conditions acceptent un public mineur et ne conservent pas les images (ou un modèle qui tourne sur le téléphone suffit) » | — | **Ouverte.** Gemini API exclu en l'état (conditions sur les moins de 18 ans). | §3d |
| H11 (faisabilité solo) | Dépend de H3 et H4 | **Plus exigeante** : le traitement sur le téléphone ajoute une contrainte technique (vision et calcul en local). | §10 |

---

## Recherche 4 — Le coût par case : sur le téléphone ou sur serveur (H8)

- **Date** : 2026-11-28.
- **Question** `[dit 2026-11-28]` : recherche complète sur le coût par image, en comparant le traitement sur le téléphone et sur serveur.
- **Méthode** : prix publics relevés le 2026-11-28 (en dollars, hors TVA), puis un modèle de coût dans `test-goku/code/cost.py`, qu'on peut relancer avec d'autres hypothèses. **Les volumes d'usage sont des hypothèses**, à confronter aux entretiens.

### 1. Ce qu'il faut réellement calculer pour une case (d'après le prototype Goku)

| Brique | Ce qu'elle fait | Type de calcul |
|---|---|---|
| B1. Séparer les couches | Aplats, trait, hachures, contours des noirs, zones de texte | Traitement d'image classique (OpenCV) : quelques millisecondes, partout |
| B2. Repères 2D | Points clés du corps et du visage, axes, enveloppes, rapports, contrôles | Petits modèles de vision (estimation de pose, détection de visage et de texte) + géométrie |
| B3. Construction 3D légère | Crâne, croix du visage, cylindres, boîtes | Interprétation : règles + modèle, ou modèle de langage avec vision (LLM) |
| B4. Textes « pourquoi » | Une phrase par étape | Gabarits, ou LLM |
| ~~B5. Générer des images d'étapes~~ | Ce que font les concurrents | **Inutile dans notre approche** : les étapes 8 à 13 viennent des couches de l'image elle-même (B1) |

### 2. Les prix relevés

**Modèles de langage avec vision, via API** (prix par million de tokens, entrée / sortie)
- Claude Haiku 5.5 : 0,10 $ / 0,50 $ (requêtes de moins de 100 000 tokens) ; Sonnet 5.5 : 2 $ / 10 $ ; −50 % en traitement par lots. [source](https://platform.claude.com/docs/en/about-claude/pricing)
- GPT-5.4 mini : 0,75 $ / 4,50 $ ; GPT-5.4 nano : 0,20 $ / 1,25 $. [source](https://developers.openai.com/api/docs/pricing?pp=env)
- Gemini Flash (à titre de comparaison seulement, exclu pour un public mineur, voir recherche 3) : 0,75 $ / 3,75 $ en prix d'introduction jusqu'au 31 décembre 2026. [source](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing?authuser=5)
- **Poids d'une image** : chez Claude, une image coûte un token par bloc de 28 × 28 pixels, avec un plafond de 1 568 tokens en niveau standard. [source](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates) Chez OpenAI, un développeur mesure environ 1 843 tokens facturés au maximum par image pour les modèles mini, à cause d'un multiplicateur absent de la documentation. [source](https://community.openai.com/t/introducing-gpt-5-4-mini-and-nano-our-most-capable-small-models-yet/1377015/6)

**Génération d'images** (l'approche des concurrents)
- Nano Banana : environ 0,039 $ par image générée. [source](https://www.myarchitectai.com/blog/nano-banana-api-pricing) gpt-image-1-mini : de 0,005 $ (basse qualité) à 0,011 $ (qualité moyenne) par image 1024 px. [source](https://developers.openai.com/api/docs/models/gpt-image-1-mini)

**Un serveur à moi** (Google Cloud Run, que Grégory connaît)
- En facturation à la requête : 0,000024 $ par vCPU-seconde, 0,0000025 $ par GiB-seconde, 0,40 $ par million de requêtes. Gratuits chaque mois : 180 000 vCPU-secondes, 360 000 GiB-secondes et 2 millions de requêtes. [source](https://goo.gle/3Inc1KA)
- Carte graphique NVIDIA L4 : 0,0001867 $ par seconde. [source](https://cloud.google.com/run/pricing/?authuser=2)

**Sur le téléphone**
- Estimation de pose (MediaPipe) : environ 0,5 ms d'inférence sur un Galaxy S25 (puce dédiée à l'IA). [source](https://aihub.qualcomm.com/jobs/jgzrlvqz5) Le premier chargement prend environ 0,7 s. [source](https://aihub.qualcomm.com/jobs/j57x172vg) Sur une puce de gamme inférieure, on mesure environ 17 ms. [source](https://huggingface.co/qualcomm/MediaPipe-Pose-Estimation)
- **LLM sur Android (Gemini Nano)** : l'API Prompt accepte des requêtes multimodales et tout tourne sur l'appareil. [source](https://developers.google.com/ml-kit/genai?authuser=5) Mais seule une liste de téléphones récents haut de gamme est compatible (Pixel 9 et 10, Galaxy S25 et S26, certains vivo X200 et X300…). [source](https://developers.google.com/ml-kit/genai)
- **LLM sur iPhone (modèle d'Apple)** : depuis la WWDC 2026, il accepte des images avec le texte, entièrement sur l'appareil. [source](https://developer.apple.com/wwdc26/guides/apple-intelligence/) Il faut un appareil compatible Apple Intelligence (`[hypothèse]` : une minorité du parc).

**Conditions des fournisseurs** (suite de H15)
- **Anthropic** permet d'intégrer son API dans des produits pour mineurs, à condition de mettre en place des mesures de sécurité et d'indiquer aux utilisateurs que le produit utilise une IA. [source](https://anthropic.com/news/updating-our-usage-policy) Côté conservation des données, OpenAI présente son offre comme une alternative à la conservation de 30 jours pratiquée par Anthropic. [source](https://www.channelinsider.com/ai/news-openai-anthropic-data-retention-private-safety-processing/)
- **OpenAI** : les journaux de contrôle des abus sont conservés jusqu'à 30 jours par défaut. [source](https://developers.openai.com/api/docs/guides/your-data?ssrid=ssr) Il ne faut pas traiter de données personnelles d'enfants de moins de 13 ans (ou de l'âge du consentement numérique) sans activer la conservation zéro des données. [source](https://developers.openai.com/api/docs/guides/safety-checks/under-18-api-guidance/index.html) Cette option est soumise à l'accord préalable d'OpenAI. [source](https://developers.openai.com/docs/guides/your-data)
- → `[hypothèse]` Envoyer **l'image** à un LLM tiers, c'est la faire conserver jusqu'à 30 jours, sauf conservation zéro accordée. Ça va contre l'argument « transitoire » de H14.

### 3. Le coût par case (résultats du modèle)

Hypothèses : une case réduite au plafond de tokens d'image ; scénario **sobre** = 3 000 tokens de texte en entrée et 2 000 en sortie ; scénario **riche** = 6 000 et 5 000.

| Option | Coût par case | Commentaire |
|---|---|---|
| **Tout sur le téléphone** (B1 + B2 + gabarits) | **0 $** de coût variable | Les coûts sont fixes : le développement, la taille de l'appli |
| **Serveur à moi, processeur seul** (2 vCPU, 2 Go, 2 à 5 s) | **0,0001 à 0,0003 $** | Le quota gratuit couvre environ 18 000 à 45 000 cases par mois |
| **Serveur à moi, carte graphique L4**, LLM open source (5 à 15 s) | **0,002 à 0,005 $** | **Piège** : une L4 allumée en continu coûte environ **484 $/mois** ; sans instance allumée, il faut subir le démarrage à froid |
| **LLM tiers qui voit l'image** : Claude Haiku 5.5 | **0,0015 à 0,003 $** | Conservation des données et règles pour mineurs à vérifier |
| GPT-5.4 nano / mini | 0,004 à 0,008 $ / 0,013 à 0,028 $ | Conservation zéro sur accord seulement |
| Claude Sonnet 5.5 | 0,03 à 0,065 $ | Plus capable, 20 fois plus cher que Haiku |
| **LLM tiers qui ne voit PAS l'image** (on lui envoie seulement les points clés en JSON, ~2 000 tokens en entrée, ~1 500 en sortie) | **≈ 0,001 $** (Haiku 5.5) à **≈ 0,019 $** (Sonnet 5.5) | L'image ne quitte pas le téléphone : cohérent avec H14 |
| **Générer 8 images d'étapes** (approche concurrents) | **0,09 à 0,31 $** | 10 à 300 fois plus cher, et c'est la source de la dérive (recherche 1) |

**Prix implicite chez un concurrent** : Sketch Steps vend ses générations entre environ 0,13 $ (forfait annuel de 400 générations à 49,99 $) et 0,40 $ (10 pièces à 3,99 $). [source](https://apps.apple.com/app/id6763632360) `[hypothèse]` Ça colle avec un coût unitaire de génération d'images de l'ordre de quelques centimes à quelques dizaines de centimes.

### 4. Le coût par utilisateur et par mois, face à ce que rapporte un abonné

**Revenu net d'un abonné** (France : TVA de 20 %, commission du store de 15 %) :
- Apple prend 15 % dans son programme pour petits développeurs (moins de 1 M$ par an). [source](https://tech-insider.org/google-play-games-level-up-fees-2026/)
- Sur Google Play, les abonnements à renouvellement automatique coûtent 10 % de frais de service, plus 5 % de frais de facturation, soit 15 %. [source](https://adapty.io/blog/google-play-billing-changes-subscriptions-fees/)

| Prix TTC | Net par mois après TVA et store |
|---|---|
| 2,99 €/mois | 2,12 € |
| 3,99 €/mois | 2,83 € |
| 29,99 €/an | 1,77 € |
| 39,99 €/an | 2,36 € |

**Coût par utilisateur et par mois** `[hypothèse sur l'usage : 8 cases/mois en usage normal, 30 en usage intensif]` :

| Option | Normal (8/mois) | Intensif (30/mois) |
|---|---|---|
| Sur le téléphone | 0 $ | 0 $ |
| Serveur processeur | 0,002 $ | 0,008 $ |
| Haiku 5.5 avec l'image (riche) | 0,03 $ | 0,10 $ |
| GPT-5.4 mini avec l'image (riche) | 0,23 $ | 0,85 $ |
| Sonnet 5.5 avec l'image (riche) | 0,52 $ | 1,95 $ |
| Générer les images d'étapes | **2,50 $** | **9,36 $** |

### 5. Ce qu'on en retire

1. **Ce qui fait le coût, c'est de générer des images, pas d'analyser la case.** L'approche validée sur Goku (repères calculés et couches tirées de l'image) coûte de 0 à quelques millièmes de dollar par case. L'approche des concurrents coûte de 0,09 à 0,31 $ par case, assez pour **manger tout le revenu d'un abonné intensif**.
2. **Le coût à l'usage n'est pas le vrai sujet, la qualité l'est.** Même avec le modèle le plus cher testé (Sonnet 5.5) qui voit l'image, un usage normal coûte environ 0,52 $ par mois pour 2,83 € de revenu net. La décision dépend donc de **H3** (quelle brique produit une bonne construction ?), pas du prix.
3. **La version gratuite coûte presque rien en local.** Une version gratuite généreuse est possible si l'analyse tourne sur le téléphone. Avec un LLM serveur, chaque utilisateur gratuit a un coût. `[hypothèse]` Avec Sonnet, un abonné à 3,99 € finance environ 15 utilisateurs gratuits à 3 cases par mois ; avec Haiku, environ 300 (en comptant 1 $ ≈ 1 €).
4. **Les LLM sur le téléphone ne couvrent pas tout le monde.** Gemini Nano et le modèle d'Apple ne tournent que sur des appareils récents. → `[hypothèse]` Il faut une base qui marche sur **tous** les téléphones (B1 et B2 en vision classique, avec des petits modèles), et un LLM en option.
5. **Le droit et le coût poussent dans la même direction** : l'image reste sur le téléphone ; seule la géométrie (points clés, axes, mesures) part au besoin vers un LLM, pour la construction 3D et les explications. C'est le moins cher, le plus sûr juridiquement (H14), et ça évite la conservation des images chez le fournisseur. Le risque : un LLM qui ne voit pas l'image fait peut-être une moins bonne construction (nouvelle hypothèse **H16**).
6. **Une carte graphique à soi n'est rentable qu'avec beaucoup de volume** : environ 484 $/mois pour une instance allumée en continu, contre quelques dollars d'API pour des milliers de cases.

### 6. Architecture la plus cohérente à ce stade `[hypothèse]`

| Étape | Où | Coût |
|---|---|---|
| B1. Séparer les couches | Téléphone (OpenCV) | 0 |
| B2. Points clés, visage, texte, rapports, contrôles | Téléphone (petits modèles) | 0 |
| B3. Construction 3D + B4. explications | Gabarits sur le téléphone, **ou** LLM serveur qui reçoit seulement la géométrie | 0 à ~0,02 $ par case |
| Images générées | Aucune | — |

## Mise à jour du registre (recherche 4)

| # | Avant | Après | Preuve |
|---|---|---|---|
| H8 « le coût par image est compatible avec un prix acceptable » | Aucune preuve | **Confirmée pour notre architecture** : de 0 à 0,065 $ par case, contre un revenu net de 1,77 à 2,83 € par abonné et par mois. **Infirmée pour l'approche « générer des images d'étapes »** dès un usage intensif. | §3, §4 |
| H15 « fournisseur compatible avec les mineurs, sans conservation » | Gemini exclu | **Précisée** : Anthropic autorise les mineurs avec des garde-fous, mais conserverait 30 jours ; OpenAI conserve 30 jours, la conservation zéro est sur accord et obligatoire pour les moins de 13 ans. → Contournement : ne pas envoyer l'image, seulement la géométrie. | §2 |
| **H16 (nouvelle)** « un LLM qui reçoit seulement la géométrie (points clés, axes, contours simplifiés), sans voir l'image, propose une construction 3D et des explications assez bonnes » | — | **Ouverte.** À tester sur les 3 cases, en comparant avec un LLM qui voit l'image. | §5 |
| H11 (faisabilité en solo) | Plus exigeante | **Précisée** : le cœur sur le téléphone, c'est de la vision classique et de petits modèles, à la portée d'un développeur ; la difficulté reste la qualité des repères (H3). | §6 |

---

## Recherche 5 — Test de construction automatique (H3, H12, H16)

- **Date** : 2026-11-28.
- **Question** `[dit 2026-11-28]` : lancer le test de construction automatique, avec de nouvelles recherches et des réflexions approfondies.
- **Fichiers** : `test-construction-auto/` (images de comparaison, résultats bruts, code relançable).
- **Étalon** : les 11 repères de la case Goku, placés à la main et vérifiés en surimpression (recherche 1, `test-goku/`). Erreurs exprimées en **cm sur la feuille** (cadre de 18 × 27,5 cm). Pour mémoire, les contrôles du pas-à-pas jouent sur 0,2 à 0,9 cm : **une erreur au-delà de 0,5 cm rend le repère inutilisable** pour un contrôle.
- **Limites** : un seul étalon chiffré (Goku) ; les deux autres cases sont jugées à l'œil. L'étalon a été fait avec la même méthode (grille et zoom) que l'option C, ce qui peut favoriser C.

### 1. Ce qui existe (recherche)

- **Pose du corps sur des illustrations** : le travail de référence (Chen & Zwicker, WACV 2022) a construit un jeu de données de 4 000 illustrations annotées avec les 17 points clés COCO. [source](https://arxiv.org/pdf/2108.01819v3) Il s'agit d'illustrations Danbooru d'un seul personnage en pied, donc pas de cases de manga cadrées serré. `[hypothèse]`
- Avec DWPose, le détecteur de personnes rate beaucoup d'illustrations anime en buste ; des utilisateurs demandent à pouvoir le court-circuiter. [source](https://github.com/Fannovel16/comfyui_controlnet_aux/issues/537)
- **Points du visage anime** : le détecteur de hysts trouve des visages anime **presque de face** et prédit 28 points. [source](https://libraries.io/pypi/anime-face-detector) Il est sous licence MIT. [source](https://huggingface.co/hysts/anime-face-detector-faster-rcnn)
- **Texte et bulles de manga** : des détecteurs dédiés existent, par exemple un RT-DETR entraîné sur environ 11 000 images de manga, webtoons et comics (bulles, texte dans les bulles, texte hors bulles), sous licence Apache 2.0. [source](https://huggingface.co/ogkalu/comic-text-and-bubble-detector)
- **Pointer au pixel près avec un LLM** : c'est un sujet de recherche actif. Une étude montre qu'un modèle qui marque d'abord un point, puis l'affine en regardant son propre marquage, améliore la précision. [source](https://arxiv.org/pdf/2509.23746)

### 2. Résultats : détecteurs « prêts à l'emploi » (sans IA générative)

| Outil | Goku (erreur moyenne sur 7 repères du corps et de la tête) | Kamehameha | Itachi / Sasuke |
|---|---|---|---|
| MediaPipe Pose (entraîné sur des photos) | **4,5 cm** (épaule E juste à 1 cm près ; le reste à 2-9 cm) | rien détecté | squelettes absurdes |
| DWPose (sur l'image entière ou sur des boîtes posées à la main) | **5,1 à 6,2 cm** ; confiance d'environ 0,2 | squelette absurde | idem |
| Visage anime (hysts) | **visage trouvé (score 0,95)** ; points à **0,34 cm** de l'œil, **0,43 cm** du nez, 0,95 cm de l'oreille | Gohan : score 0,01 (inutilisable) | profils : faux positifs seulement (0,01-0,02) |

→ Les détecteurs de pose du corps entraînés sur des photos **échouent** sur des cases de manga. Le détecteur de visage anime **fonctionne sur les visages presque de face**, et seulement eux.

### 3. Résultats : trois façons de faire placer les repères par une IA

Chaque IA a reçu la même consigne (11 repères + le cercle du crâne + un plan de construction), dans une session neuve qui n'avait jamais vu l'étalon :
- **A. L'IA voit la case, un seul regard**, sans outil.
- **B. L'IA ne voit pas la case** : elle reçoit seulement la géométrie (points du visage détectés, polygones simplifiés des aplats, grille de densité d'encre).
- **C. L'IA voit la case et peut mesurer** : recadrages agrandis, grilles de coordonnées, comme j'ai procédé pour l'étalon.

| | A. Vision, un regard | B. Géométrie seule | C. Vision + mesure |
|---|---|---|---|
| Erreur moyenne | **1,70 cm** | **2,14 cm** | **0,34 cm** |
| Visage / corps | 0,99 / 2,11 cm | 1,41 / 2,56 cm | 0,19 / 0,42 cm |
| Pire repère | 4,1 cm (autre épaule) | 7,5 cm (poing au premier plan) | 0,91 cm (autre épaule) |
| Repères sous 0,5 cm | 3 / 11 | 1 / 11 | **8 / 11** |
| Repères sous 1 cm | 5 / 11 | 3 / 11 | **11 / 11** |
| Centre du crâne | 1,64 cm | 0,39 cm | 0,36 cm |
| Plan de construction | Ligne d'action mal orientée | Contresens sur la tête (« basculée en arrière ») et sur le poing | Juste : ligne d'action, croix inclinée, cylindres, boîte en perspective pour le poing |
| Effort de l'IA dans ce test | 1 appel, ~26 s | 1 appel, ~136 s | 17 appels d'outils, ~101 s |

Note : la solution C retombe exactement sur la position de l'œil de l'étalon. La pupille est un petit cercle très net, donc c'est plausible, mais je ne peux pas exclure qu'elle ait vu mes fichiers malgré la consigne. Ses autres repères diffèrent de l'étalon de 0,1 à 0,9 cm, ce qui va dans le sens d'une mesure indépendante.

### 4. Ce qu'on en retire

1. **H3 (construction automatique fidèle) : faisable, mais pas comme prévu.** Ni les détecteurs du commerce ni un simple regard d'IA ne suffisent. Ce qui marche, c'est une **IA qui voit la case et qui mesure en boucle** (recadrer, poser une grille, vérifier). Elle tient la précision exigée par les contrôles sur ce cas. C'est exactement la méthode que j'ai suivie à la main pour le prototype.
2. **H16 (IA sans l'image) : infirmée** dans ce test. Sans la case, l'IA se trompe de plusieurs centimètres sur le corps (coude à 5,4 cm, poing à 7,5 cm). La géométrie qu'on pourrait extraire sur le téléphone n'est pas assez riche, puisque les détecteurs de pose échouent. Le raisonnement tourne en rond : pour bien décrire la géométrie, il faudrait déjà avoir les bons repères.
3. **Ça crée une tension avec les recherches 3 et 4.** La meilleure qualité demande d'**envoyer la case à une IA en ligne qui la regarde plusieurs fois**. C'est plus cher que prévu (`[hypothèse]` de l'ordre de 0,05 à 0,25 $ la case avec un modèle de la gamme Sonnet, à cause des recadrages successifs), et c'est contraire à l'architecture « l'image reste sur le téléphone » (H14), à cause de la conservation des données chez les fournisseurs.
4. **Quatre façons de sortir de cette tension** `[hypothèses]` :
   - **(a) L'utilisateur pose lui-même les repères.** L'appli lui demande de toucher une dizaine de points sur sa case (bout du nez, menton, épaules, coudes, poignets…), en pré-remplissant le visage quand le détecteur anime le trouve. Tout le reste se **calcule** sur le téléphone : tiers, fils à plomb, rapports, contrôles, cercle du crâne, cylindres. C'est gratuit, précis (il voit sa case en grand), juridiquement propre, et ça marche sur tous les téléphones. Le prix : 30 à 60 secondes d'effort, peut-être même agréables (on « lit » la case avant de la dessiner). → nouvelle hypothèse **H17**.
   - **(b) IA en ligne avec mesure en boucle**, en traitement transitoire et sans conservation des données (conservation zéro ou équivalent). Meilleure automatisation, mais un coût et un risque juridique « moyen » (architecture D de la recherche 3).
   - **(c) IA de vision sur le téléphone** (modèle d'Apple, Gemini Nano) qui ferait la même boucle de mesure. Qualité inconnue, et seulement sur des téléphones récents. À tester.
   - **(d) Entraîner un détecteur de points clés dédié au manga**, qui tournerait sur le téléphone. C'est la meilleure solution à long terme, mais il faut des données annotées, avec leur question de licence (recherche 3, §7), et ça sort de l'appétit d'une première version.
5. **Ce qui est déjà automatisable avec certitude** : séparer les couches (recherche 1 et prototype) ; détecter le texte à omettre (détecteurs dédiés) ; trouver les visages presque de face ; **tout le calcul géométrique à partir des repères** (tiers, rapports, contrôles, construction 3D légère). La seule brique qui manque, c'est le placement des ~10 repères du corps.

## Mise à jour du registre (recherche 5)

| # | Avant | Après | Preuve |
|---|---|---|---|
| H3 « construction automatique qui colle à la case » | Ouverte, risque confirmé | **Partiellement confirmée** : faisable avec une IA qui voit la case et mesure en boucle (0,34 cm, 11/11 repères sous 1 cm, 1 cas). **Infirmée** pour les détecteurs de pose du commerce (4,5 à 6 cm) et pour une IA en un seul regard (1,7 cm). | §2, §3 |
| H12 « une couche 2D de justesse calculée suffit » | Ouverte, prioritaire | **Le calcul est confirmé** : une fois les ~10 repères placés, tout le reste se calcule (prototype Goku). **Le placement des repères reste le point dur.** | §4 |
| H16 « une IA sans l'image propose une bonne construction » | Ouverte | **Infirmée** dans ce test (2,1 cm en moyenne, jusqu'à 7,5 cm). | §3 |
| H8 « coût compatible » | Confirmée pour notre architecture | **Nuancée** : l'option (b), mesure en boucle, coûte plus cher que prévu (~0,05-0,25 $ la case, `[hypothèse]`). Les options (a) et (c) restent à ~0 $. | §4 |
| **H17 (nouvelle)** « l'utilisateur accepte de poser lui-même ~10 repères (30 à 60 s) sur sa case, et les place assez justement pour que les contrôles soient utiles » | — | **Ouverte, prioritaire** : c'est la voie la moins chère, la plus sûre juridiquement et la plus robuste. À tester avec Grégory et en entretien. | §4 |

## Ce qui reste à faire en phase 2

1. **Test en main des concurrents** (fait par Grégory en parallèle) : passer les 3 images dans Sketchwise (Android), LlamaGen (web), Rest of the Owl (plateforme à vérifier), Gemini ou ChatGPT. Pour chaque image, noter : la construction colle-t-elle à la case ? les étapes restent-elles fidèles ? le rendu manga est-il traité ? pourrait-il dessiner en suivant ? y a-t-il des points de contrôle ? une couche 2D de justesse, ou seulement des « formes de base » génériques ?
2. **Test sans appli de H5, H12 et H13** : Grégory dessine la case de Goku en suivant le pas-à-pas fait à la main (`test-goku/`).
3. **H17** : prototype « je touche 10 points sur ma case » → génération automatique des repères et des contrôles ; tester la précision des points posés par Grégory sur les 3 cases.
4. **H14** : consultation d'un avocat en propriété intellectuelle avant un lancement payant.
