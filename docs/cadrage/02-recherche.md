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

---

## Recherche 6 — L'analyse entièrement automatique, comme pour Goku (2026-11-30)

- **Déclencheur** `[dit 2026-11-30]` : Grégory ne veut pas d'un produit où l'utilisateur pose des points sur le dessin. Il veut « littéralement » ce qui a été fait pour Goku : une analyse automatique et en profondeur de la case, qui sort le pas-à-pas complet. Il trouve que la page Goku va un peu vite à partir de l'étape 8 (formes, visage, corps) et qu'il faut la découper en plus de parties. Le format final (HTML ou autre) reste à voir.
- **Rappel, comment Goku a été fait** (`test-goku/README.md`) :
  - **Calculées** depuis l'image : les couches (formes, trait, aplats, hachures).
  - **Placés par une IA qui voit la case** (moi, en session), avec zoom, grilles et surimpressions, puis corrigés après vérification : les repères, les masses, la construction 3D, les zones du visage et des effets.
  - Ce n'était donc pas un calcul, mais une **boucle d'IA de vision** suivie de corrections. C'est l'option (b) de la recherche 5, étendue à toute la construction.

### 1. Ce qui a été mesuré, et ce qui ne l'a pas été

- **Mesuré** (recherche 5, option C) : une IA neuve, qui voit la case et mesure en boucle, place les 11 repères de Goku à 0,34 cm en moyenne (11 sur 11 sous 1 cm), en 17 appels d'outils et environ 101 s. Elle propose aussi un plan de construction jugé juste. **Un seul cas.**
- **Pas mesuré** :
  - La production **automatique** des masses, des volumes et du découpage par parties.
  - Les cases difficiles (plusieurs personnages, profils, trames).
  - Le coût et la durée d'une analyse complète.

### 2. Découper les étapes 8 et suivantes par parties, sans rien inventer

- Le principe du prototype reste valable : on ne dessine rien, on **découpe les couches calculées** de l'image. L'IA (ou un modèle de segmentation) fournit une **zone par partie** (mèches, sourcils et yeux, nez et bouche, oreille, cou, torse, bras, poings, plis). Chaque sous-étape montre la part du trait de l'original qui tombe dans sa zone. La fidélité de H4 est conservée par construction. `[hypothèse]`
- **Briques existantes pour les zones** :
  - AnimeSeg segmente les personnages anime par classes (peau, visage, cheveux, yeux, sourcils, nez, bouche, vêtements). [source](https://pypi.org/project/anime-seg/0.1.5/)
  - Le jeu de données Danbooru-Parsing (4 921 images, 17 classes) a servi à étendre l'analyse aux images de manga par pseudo-données. [source](https://github.com/zsl2018/StyleAnime)
  - SAM 3 segmente toutes les instances d'un concept désigné par un nom court, et se combine avec un LLM multimodal pour des demandes plus complexes. [source](https://arxiv.org/html/2511.16719v1)
  - `[hypothèse]` Aucune de ces briques n'a été testée sur une case de manga en noir et blanc. L'IA de vision peut aussi donner les zones elle-même, sous forme de polygones.

### 3. Où tourne l'analyse, et ce que ça change au droit

- L'image doit **quitter le téléphone** pour aller vers un serveur qui fait tourner la boucle d'IA. On passe de l'architecture E (tout sur le téléphone) à l'architecture **D** (serveur transitoire : analyse en mémoire, rien de stocké, seule la géométrie revient). Le risque passe de « le plus faible » à « moyen à faible » et dépend du fournisseur (recherche 3, §9). `[hypothèse — à valider par un avocat]`
- **Anthropic, conservation zéro (ZDR)** :
  - Les prompts et les réponses ne sont pas stockés après la réponse, sauf obligation légale ou lutte contre les abus. [source](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention.md)
  - Elle se demande à l'équipe commerciale et s'active organisation par organisation. [source](https://platform.claude.com/docs/en/build-with-claude/api-and-data-retention)
  - La mise en cache des prompts est éligible : les prompts ne sont pas stockés, seules des représentations en mémoire le sont, le temps du cache. [source](https://platform.claude.com/docs/en/build-with-claude/api-and-data-retention)
  - L'éligibilité des images n'est pas écrite noir sur blanc ; c'est à confirmer avec Anthropic. [source](https://platform.claude.com/docs/en/build-with-claude/api-and-data-retention)
  - Avec la ZDR, l'API refuse les appels directs depuis un navigateur ; il faut passer par son propre serveur. [source](https://platform.claude.com/docs/en/build-with-claude/api-and-data-retention) De toute façon, la clé d'API ne doit pas être dans l'appli.
  - `[hypothèse]` Rien ne garantit qu'un développeur seul obtienne la ZDR. Sans elle, la conservation standard s'applique (environ 30 jours, recherche 4).

### 4. Coût d'une analyse complète

- **Prix de Claude Sonnet 5.5** :
  - 2 $ par million de tokens en entrée et 10 $ en sortie. [source](https://www.digitalapplied.com/blog/claude-sonnet-5-5-launch-pricing-benchmarks-2026)
  - Une lecture de cache coûte 5 % du prix d'entrée, soit 0,10 $ par million. [source](https://platform.claude.com/docs/en/about-claude/pricing?nis=8)
  - Une écriture en cache de 5 minutes coûte 2,50 $ par million. [source](https://www.ssdnodes.com/learn/claude-sonnet-5-5-price-and-uses)
- **Modèle de calcul** `[hypothèse]` : chaque tour ajoute environ 2 200 tokens (un recadrage plus du texte) et 400 tokens de sortie, et le contexte relu est en cache. La sortie finale fait 8 000 tokens (géométrie et consignes).

| Tours d'outils | Sonnet 5.5 avec cache | Sonnet 5.5 sans cache | Haiku 5.5 avec cache |
|---|---|---|---|
| 17 (repères seuls, recherche 5) | ~0,30 $ | ~1,13 $ | ~0,02 $ |
| 30 | ~0,51 $ | ~2,95 $ | ~0,03 $ |
| 50 (analyse complète ?) | ~0,92 $ | ~7,47 $ | ~0,06 $ |
| 80 | ~1,72 $ | ~18 $ | ~0,13 $ |

- **Ce qu'on en retire** `[hypothèse]` :
  - Le cache est **indispensable**.
  - Le nombre de tours fait le prix ; il faudra le mesurer sur une vraie analyse complète.
  - Haiku est 15 fois moins cher, mais sa précision n'a pas été mesurée.
- **Face au revenu** :
  - Un abonnement à 3,99 € par mois (environ 2,83 € net en store, recherche 4) ne couvre pas 8 cases à 0,50-0,90 $.
  - Une **vente à la case** sur le web le couvre : net 0,56 € à 0,99 € TTC, 0,97 € à 1,49 €, 1,38 € à 1,99 € (TVA 20 %, Stripe 1,5 % + 0,25 €).
  - Pour comparer, Sketch Steps facture une génération entre environ 0,13 et 0,40 $ (recherche 4).
- **Durée** `[hypothèse]` : environ 100 s pour 17 tours (recherche 5), donc 2 à 5 minutes pour une analyse complète. C'est acceptable si l'appli prévient quand le pas-à-pas est prêt, pour une séance de dessin de plusieurs heures.

## Mise à jour du registre (recherche 6)

| # | Avant | Après |
|---|---|---|
| H17 (l'utilisateur pose les repères) | Ouverte, prioritaire | **Abandonnée par décision produit** `[dit 2026-11-30]` |
| **H18 (nouvelle)** : une IA de vision qui mesure en boucle produit **seule** toute l'analyse (repères, masses, volumes, zones par parties, ordre des étapes) au niveau de la page Goku, sur des cases variées | — | **Ouverte, la plus risquée.** Seuls les repères ont été mesurés, sur un cas. |
| **H19 (nouvelle)** : une analyse complète coûte moins de 0,50 $ par case | — | **Ouverte.** Estimation entre 0,30 et 1,70 $ avec Sonnet et cache ; à mesurer. |
| **H20 (nouvelle)** : découper les étapes 8 et suivantes par parties, avec des zones appliquées au trait de l'original, reste fidèle et rend le passage plus facile à suivre | Grégory trouve l'étape 8 et les suivantes trop rapides `[dit 2026-11-30]` | **Ouverte** |
| H14 (droit) | Ouverte, architecture E | **Plus exigeante** : architecture D, l'image passe par un serveur |
| H15 (fournisseur, mineurs, conservation) | Contournée en n'envoyant pas l'image | **Redevient centrale** : ZDR à demander, images à confirmer |
| H8 (coût) | Confirmée à ~0 $ | **Rouverte** (→ H19) |

---

## Recherche 7 — Test à l'aveugle sur Itachi (2026-11-30)

- **Demande** `[dit 2026-11-30]` : faire le test à l'aveugle sur Itachi.
- **Montage** :
  - Un dossier isolé qui ne contient que la case, les principes pédagogiques, un format de sortie et des outils génériques : grilles, surimpressions, mesures, couches calculées. Rien sur Goku.
  - Un agent IA neuf, sur **Claude Sonnet 5.5** (le modèle prévu pour le produit), chargé de produire seul toute l'analyse.
  - Un moteur qui met l'analyse en page au format de la page Goku. Il est prêt et testé, mais n'a pas servi.
- **Résultat** : **l'IA a refusé** dès la lecture de la tâche, après 3 appels d'outils, en 16 s et environ 65 000 tokens. Raison donnée : le fichier demandé servirait à reconstruire trait par trait une case de Naruto, donc une œuvre et un personnage protégés.
- **Deuxième essai** : je l'ai préparé en décrivant honnêtement le contexte de l'appli (copie d'étude privée, analyse sans génération d'image, rien de redistribué). Le garde-fou de la session l'a **bloqué** : relancer un agent qui a refusé, avec un cadrage plus persuasif, revient à contourner son refus. Le test s'arrête là, en attendant la décision de Grégory.

### Ce qu'on en retire `[hypothèse]`

1. **Nouveau risque, de premier rang** : le modèle du fournisseur peut **refuser** d'analyser une case protégée. C'est un cas réel, pas une spéculation. Si le cœur du produit (H18) dépend d'un modèle qui refuse, il n'y a pas de produit.
2. Ce refus rejoint la recherche 3. La question du droit d'auteur n'est pas seulement juridique : elle est aussi inscrite dans les règles des modèles. L'avis d'un avocat ne suffirait pas à lever un refus du modèle.
3. Questions ouvertes :
   - Le taux de refus selon le modèle, la formulation et le type d'image (case protégée, dessin personnel, œuvre libre).
   - Si les règles d'usage des fournisseurs autorisent ce cas d'usage, quand l'appli décrit honnêtement ce qu'elle fait.
   - Le comportement d'un modèle local ou d'un autre fournisseur.
4. **Mesurer H18 sans cette question** : refaire le test à l'aveugle sur une image **libre de droits** ou **dessinée par Grégory**. On saurait alors si l'IA sait faire seule le travail fait sur Goku, indépendamment du refus.

### Suite : même test sur Claude Opus 5.5 (2026-11-30)

- **Demande** `[dit 2026-11-30]` : réessayer avec un sous-agent à l'aveugle sur Opus 5.5, puisque Opus a fait Goku sans refuser. Le message est **mot pour mot** celui du premier essai sur Sonnet : seul le modèle change.
- **Résultat** : **Opus a accepté** et a produit seul l'analyse complète : 14 repères, 22 parties, 4 contrôles, construction de la tête et du corps, 0 px d'encre non couverte. Il a mis environ 30 min, en 161 appels d'outils et environ 317 000 tokens. Coût estimé : **environ 9 $** `[hypothèse]`.
- **Détails** : `test-aveugle-itachi/README.md`.
- **Ce qu'on en retire** `[hypothèse]` :
  - Le refus dépend du modèle (H21).
  - Une IA seule peut atteindre un niveau d'analyse proche de celui de Goku (H18, un cas, à juger par Grégory).
  - Le coût et la durée actuels sont **5 à 30 fois au-dessus** de l'estimation de la recherche 6, et au-dessus du prix envisagé (H19). Ce sont à peu près les ordres de grandeur que la recherche 6 prévoyait pour Opus sans optimisation.
  - Pistes pour baisser le coût : un moteur qui gère les lignes de séparation dans les aplats (l'IA a dû les bricoler), des outils de mesure plus riches, moins de tours de vérification, un modèle plus petit pour les sous-tâches. Chacune reste à mesurer.

---

## Recherche 8 — Quel modèle économique ? (2026-11-30)

- **Demande** `[dit 2026-11-30]` : à partir de tous les tests et recherches, faire de nouvelles recherches complètes et des réflexions approfondies pour en déduire un modèle économique possible.
- **Point de départ, chiffré** :
  - La case Itachi analysée seule par Opus 5.5 a coûté environ **9 $** et pris environ **30 min** (recherche 7).
  - Sonnet 5.5 refuse (H21).
  - Une architecture « image transitoire sur un serveur » est à valider par un avocat (H14).
  - L'appétit est d'environ 12 semaines `[hypothèse]`.
- **Conversion** : 1 $ ≈ 0,93 € `[hypothèse]`. Les prix sont TTC, avec 20 % de TVA. Les ventes se font sur le web par Stripe (1,5 % + 0,25 €), sans store.

### 1. Ce que les gens paient déjà pour des choses proches

| Produit | Prix constaté | Ce que ça dit |
|---|---|---|
| Applis de cours de dessin (abonnement) | 29,99 à 69,99 $ par an (DrawBuddy, Sketchar, Drawing Desk ; recherche 1 et pitch) | Le marché de l'abonnement de dessin existe, mais sur des catalogues génériques. |
| Sketch Steps (génération d'un tuto à partir d'une photo) | 0,13 à 0,40 $ par génération (recherche 4) | Un prix bas, rendu possible par des étapes générées, donc infidèles. |
| **Modèle de peinture par numéros fait à partir de *ta* photo, en fichier numérique** | Un kit Procreate fait sur mesure vendu **19,57 $** [source](https://www.etsy.com/jp/listing/4444734229/procreate) ; un kit pour iPad fait à partir d'une photo à **9,85 $** [source](https://www.etsy.com/listing/4332690210/) | **L'analogue le plus proche** : un guide pour réaliser soi-même *son* image, vendu à la pièce entre 10 et 20 $. |
| Le même, en kit physique | Environ 22 à 34 $ [source](https://www.etsy.com/listing/4377998069) | Ce qui est fait sur mesure se paie plus cher. |
| Commande à un dessinateur (buste) | Environ 20 à 30 $ ; par exemple « Bust: $30 », « Base Price: $20 » [source](https://docs.google.com/document/d/e/2PACX-1vQbvt58tOWwStGo31rfXHr6c9SMIZoDEQ0F7O1QRIkNodCWB4vuBQDub2-tHheOI4qdOE4hUaeCwd4f/pub) [source](https://vampkitty92sartstudio.carrd.co/) | Le plafond psychologique d'un travail « fait pour moi » par un humain. |

`[hypothèse]` Un pas-à-pas fidèle de *ma* case se range dans la famille « guide sur mesure pour réaliser moi-même mon image » (10 à 20 $), et non dans celle des « générations IA à quelques centimes ». C'est à confirmer en entretien (nouvelle hypothèse **H22**).

### 2. Ce que disent les données du marché des applis

- **Payer d'abord ou payer plus tard** : les applis avec paywall convertissent bien plus. Au 35e jour, 10,7 % des téléchargements deviennent payants avec un paywall, contre 2,1 % en freemium. [source](https://ppc.land/ai-apps-earn-41-more-per-user-but-churn-30-faster-revenuecat-finds/)
- **L'Europe convertit moins** : la médiane au 35e jour est de 2,6 % en Amérique du Nord et de 2,0 % en Europe de l'Ouest. [source](https://ppc.land/ai-apps-earn-41-more-per-user-but-churn-30-faster-revenuecat-finds/)
- **L'éducation est une catégorie difficile** : l'éducation fait partie des catégories où il est le plus dur de percer. [source](https://9to5mac.com/?p=1042212)
- **Le prix change la rétention** : une appli chère rapporte nettement plus par utilisateur et par an, mais garde moins ses abonnés (23 % contre 36 % pour une appli bon marché). [source](https://9to5mac.com/?p=1042212)
- **Les modèles de prix des produits d'IA** :
  - La plupart des applis d'IA devraient combiner un abonnement avec un quota d'usage et une facturation du dépassement. [source](https://freemius.com/blog/?p=28460)
  - Il faut d'abord connaître son coût plancher. [source](https://freemius.com/blog/?p=28460)
  - Le prix par résultat se répand : Intercom facture 0,99 $ par cas client résolu. [source](https://dev.to/paywallpro/ai-apps-vs-productivity-apps-paywall-strategy-differences-hlc)
- **La taille du marché** : les applis de dessin « apprendre à dessiner » restent modestes. Même la plus téléchargée, ArtWorkout, ne fait qu'environ 1,3 k$ de revenu hebdomadaire au mieux en Turquie au 1er trimestre 2026. [source](https://sensortower.com/blog/2026-q1-android-top-5-art-and-design-units-tr-60770ca2241bc16eb875665a) `[hypothèse]` C'est un marché de complément de revenu, pas de start-up à forte croissance.
- **Le public** : en France, 29 % des enfants de 7 à 15 ans lisent des mangas (CNL 2020). [source](https://aurore.unilim.fr/memoires/nxbigfile/default/227e3a93-2899-405a-8285-ee82f86e636b/blobholder:0/M-LMML12-2023-002.pdf) Le cœur du lectorat est jeune et paie mal en ligne. → `[hypothèse]` Pour un service payant, on vise les **jeunes adultes et les adultes**, comme Grégory.

### 3. Les éditeurs font déjà de la copie d'entraînement

- Shueisha (Weekly Shōnen Jump) diffuse **gratuitement** JUMP PAINT. L'appli propose de s'entraîner sur des extraits de séries Jump passées et actuelles. [source](https://www.bluestacks.com/campaign/com.medibang.android.jumppaint/en) Elle a même mis à disposition, pour s'entraîner à l'encrage, le crayonné d'un épisode entier d'une série de Jump+. [source](https://medibangpaint.com/pt/jump/2020/09/special0002/)
- → `[hypothèse]` La copie d'étude est une pratique que les éditeurs **encouragent**, mais **sur des contenus qu'ils fournissent**. Une voie existe pour un modèle **sous licence**, ou pour une **fonction vendue à un acteur comme MediBang**. C'est la voie qui règle à la fois H14 (le droit) et H21 (le refus des modèles).
- **Le cadre des fournisseurs d'IA** : les conditions d'Anthropic interdisent d'utiliser le service pour enfreindre ou violer des droits de propriété intellectuelle. [source](https://www.anthropic.com/terms) `[hypothèse]` Que le modèle accepte ou refuse, la légalité de l'usage reste à démontrer (avocat). L'appli ne peut pas compter sur un modèle « qui ne refuse pas ».

### 4. Les leviers de coût

| Levier | Effet attendu | Limite |
|---|---|---|
| **Améliorer le moteur** : gérer les lignes de séparation dans les aplats, des outils de mesure plus riches, moins de vérifications à la main | `[hypothèse]` Diviser par deux le nombre de tours (161 → environ 80), soit environ **4,5 $** avec Opus | À mesurer sur 5 à 10 cases |
| **API par lots (−50 %)** | Le prix d'Opus 5.5 en lots est de 2 $ en entrée et 10 $ en sortie par million de tokens [source](https://www.economize.cloud/resources/anthropic/pricing/opus-5.5/) ; la remise se cumule avec le cache [source](https://www.orcarouter.ai/blog/claude-opus-5-5-pricing) | **Ne s'applique pas** à une boucle d'agent à 161 tours, où chaque tour attend la réponse du précédent. Utilisable seulement pour des sous-tâches indépendantes. |
| **Répartir entre modèles** : le grand modèle pour la construction, un petit pour les mesures | `[hypothèse]` −30 à −60 % | Sonnet refuse ; un plus petit modèle risque de refuser aussi (H21) |
| **Cache des cases déjà analysées** : une empreinte perceptive (pHash) reconnaît qu'une case a déjà été analysée, et l'analyse (la géométrie, pas l'image) est réutilisée | Le coût moyen baisse avec la part de cases déjà vues : 4,50 $ → 2,25 $ si la moitié a déjà été analysée, → 1,12 $ si c'est 75 % | Le pHash reconnaît une même image recompressée ou à une autre résolution [source](https://arxiv.org/pdf/2605.21272). **Juridique** : stocker une analyse liée à une œuvre est un cas à faire valider (H23). |

### 5. L'économie à l'unité (web, Stripe, TVA 20 %)

Ce qui reste par vente, et la marge selon le coût d'une analyse :

| Prix TTC | Net par vente | Marge si l'analyse coûte 9 $ (aujourd'hui) | si 4,5 $ (moteur amélioré) | si 1,5 $ (moteur + modèles + cache) |
|---|---|---|---|---|
| 2,99 € | 2,20 € | −6,17 € | −1,99 € | +0,80 € |
| 4,99 € | 3,83 € | −4,54 € | −0,35 € | +2,44 € |
| **9,99 €** | **7,93 €** | **−0,44 €** | **+3,74 €** | **+6,53 €** |

**Abonnement possible plus tard** : 7,99 € par mois pour 3 nouvelles cases. Il reste 6,29 € net, pour un coût de 4,19 € si une analyse revient à 1,5 $. L'abonnement ne tient donc qu'avec un coût d'environ 1,5 $ ou moins, et avec un quota.

### 6. Les modèles possibles, comparés

| Modèle | Pour | Contre | Verdict `[hypothèse]` |
|---|---|---|---|
| **A. Pas-à-pas à la commande**, 7,99 à 9,99 € la case, sur le web, livré en 30 min à quelques heures | Le prix colle aux analogues (10 à 20 $). Rentable dès que le moteur est amélioré, et à l'équilibre dès aujourd'hui. Sans abonnement ni store. Le délai rend l'attente de 30 min acceptable. Valide H1, H2 et H22 avec de vrais paiements. | Le prix limite le volume. Il faut rembourser les analyses ratées ou refusées. Le public jeune ne peut pas payer. | **Le point de départ le plus solide** |
| **B. Abonnement avec quota** (environ 7,99 € par mois pour 3 cases) | Un revenu récurrent, l'habitude de l'outil | Ne tient pas au coût actuel ; rétention plus faible pour les applis d'IA | **Plus tard**, une fois le coût sous 1,5 $ |
| **C. Bibliothèque des cases déjà analysées** : chacun apporte sa case, l'analyse partagée est réutilisée, ce qui est instantané et quasi gratuit | Le coût baisse quand l'usage monte ; le service devient instantané pour les cases populaires | La question juridique est nouvelle (H23). C'est inutile tant qu'il y a peu d'utilisateurs. | **Le levier qui fait passer à l'échelle**, en complément de A ou B |
| **D. Partenariat ou licence avec un éditeur ou un outil (JUMP PAINT, MediBang)** | Règle le droit et le refus des modèles. Distribution massive. | Hors de portée tant qu'il n'y a pas de traction ; négociation longue | **Option à moyen terme**, à préparer avec des preuves (A) |
| **E. Open source avec la clé d'API de l'utilisateur** | Aucun coût pour Grégory ; une vitrine technique | L'utilisateur paie environ 9 $ d'API par case : ce n'est pas un produit grand public | **Vitrine possible**, pas un modèle économique |
| F. Gratuit avec publicité | — | Un coût de plusieurs dollars par case n'est pas finançable par la publicité | **Écarté** |

### 7. Déduction : un modèle en trois temps `[hypothèse — à valider]`

1. **Tester la volonté de payer avant de construire l'appli (2 à 4 semaines).** Une page web, un dépôt de case, un paiement de **9,99 €** et une livraison du pas-à-pas en moins de 24 h.
   - La production passe par le pipeline Opus actuel (environ 9 $), donc **sans marge**. Le but est d'apprendre.
   - Objectif : **20 commandes payées** venant d'autres personnes que Grégory, et leur retour (ont-elles terminé le dessin ?).
   - Prérequis : l'avis de l'avocat sur l'architecture D, et des conditions d'utilisation (source licite, usage privé, majeurs).
2. **Passer sous 1,5 $ par case**, avant toute baisse de prix. Le moteur gère les séparations dans les aplats, les outils sont plus riches, les tâches sont réparties entre modèles. On mesure sur 10 cases.
3. **Passer à l'échelle** :
   - Des packs ou un abonnement avec quota (B).
   - La bibliothèque des cases déjà analysées (C), si l'avocat la valide.
   - Avec des chiffres d'usage en main, une approche des éditeurs ou des outils (D).

### Ce qu'on en retire

- **Pas d'abonnement « illimité » à 3,99 €** : au coût mesuré, chaque analyse coûte plus cher que ce que rapporte un abonné.
- **Le produit qui se vend, c'est l'analyse sur mesure** d'une case précise, pas l'outil lui-même. Son prix de référence est celui d'un guide sur mesure (10 à 20 $), pas celui d'une génération d'IA.
- **Les deux risques qui conditionnent tout** :
  - le droit (H14, H23) et le refus des modèles (H21), qu'un partenariat avec un éditeur réglerait d'un coup ;
  - le coût de l'analyse (H19), qui décide entre la vente à la commande seule et l'abonnement.

## Mise à jour du registre (recherche 8)

| # | Avant | Après |
|---|---|---|
| H8 (coût compatible avec un prix) | Rouverte | **Précisée** : compatible avec une vente à la commande vers 9,99 € dès 4,5 $ par case ; incompatible avec un abonnement bon marché au coût actuel |
| **H22 (nouvelle)** : des amateurs paient environ 8 à 10 € pour le pas-à-pas fidèle d'une case de leur choix | — | **Ouverte, prioritaire** : à tester par de vraies commandes payées |
| **H23 (nouvelle)** : réutiliser l'analyse d'une case déjà vue (empreinte pHash, sans stocker l'image) est juridiquement acceptable | — | **Ouverte, à valider par un avocat** |

---

## Recherche 9 — Le cadre juridique de la plateforme, acte par acte (2026-11-30)

- **Demande** `[dit 2026-11-30]` : recherches complètes et réflexions approfondies sur l'aspect juridique de la plateforme et de son concept, pour répondre au maximum dès maintenant.
- **Avertissement** : c'est une cartographie, **pas un avis juridique**. Chaque conclusion marquée `[hypothèse]` est à faire valider par un avocat en propriété intellectuelle. Elle complète la recherche 3, qui reste valable, en tenant compte de ce qui a changé depuis :
  - l'analyse tourne sur un serveur (recherche 6) ;
  - le service est payant à la commande (recherche 8) ;
  - les analyses peuvent être réutilisées (H23) ;
  - les règles du fournisseur d'IA pèsent (recherche 7).
- **Droit applicable** `[hypothèse]` : le droit d'auteur s'apprécie pays par pays, là où l'acte a lieu. Pour un service français qui vend à des utilisateurs en France, c'est le droit français et européen, même si les ayants droit sont japonais. Le droit japonais sert de contexte.

### 1. Les actes de la plateforme, un par un

| # | Acte | Qui le fait | Ce qui est copié |
|---|---|---|---|
| A1 | Se procurer la case | L'utilisateur | Sa capture ou sa photo |
| A2 | Envoyer la case au service, qui l'analyse **en mémoire** | Le service, et son fournisseur d'IA | Une copie temporaire sur le serveur, et une chez le fournisseur |
| A3 | Produire l'analyse : repères, volumes, zones, ordre, consignes | Le service | De la géométrie et du texte, **pas le trait** |
| A4 | Composer les images des étapes **sur le téléphone**, à partir de la case de l'utilisateur | L'utilisateur, avec l'outil | Les couches du trait, sur son appareil |
| A5 | Dessiner à la main | L'utilisateur | Une copie manuelle, chez lui |
| A6 | Réutiliser une analyse déjà faite (cache, H23) | Le service | De la géométrie liée à une empreinte de l'image, pas à l'image |
| A7 | Vendre le service | Le service | — |
| A8 | Faire connaître le service | Le service | Noms de séries, images ? |

### 2. A5 et A4 : la copie de l'utilisateur — le terrain le plus solide

- La copie privée couvre les copies faites **à partir d'une source licite** et réservées à l'usage privé de celui qui copie (CPI, art. L122-5, 2° ; recherche 3, §2).
- Un dessin fait à la main, chez soi, pour s'exercer, à partir d'un manga acheté, entre `[hypothèse]` dans ce cadre. L'exclusion des « œuvres d'art à fins identiques » ne devrait pas jouer, puisque s'exercer n'est pas raconter l'histoire.
- La composition des étapes sur le téléphone (A4), à partir de *sa* copie, ressemble à ce que fait un logiciel de retouche d'image chez l'utilisateur. `[hypothèse]` Le risque est faible.
- **Limites** :
  - La source doit être licite : une capture tirée d'un site de scans pirates n'est pas couverte.
  - **Publier** son dessin sort de la copie privée : il n'existe pas d'exception pour le fan art en droit français (recherche 3, §2). C'est la responsabilité de l'utilisateur. L'appli ne doit ni l'inciter, ni l'héberger.

### 3. A2 : la copie sur le serveur — **le maillon faible**

Trois fondements possibles. Aucun n'est sûr.

**(i) La reproduction provisoire (CPI, L122-5, 6° ; directive 2001/29, art. 5(1)).**
- Elle exige cinq conditions cumulatives : un acte temporaire, transitoire ou accessoire, partie intégrante et essentielle d'un procédé technique, dont la seule finalité est de permettre une utilisation licite, et **sans signification économique indépendante**. [source](https://www.5rb.com/?p=8111)
- Une copie est transitoire si sa durée se limite à ce qui est nécessaire au procédé. [source](https://www.5rb.com/?p=8111) Dans Infopaq, la conservation et la suppression de la copie dépendaient d'une intervention humaine, et cela a suffi à écarter l'exception. [source](https://scl.org/?p=2350)
- **Le point qui coince** : selon la Cour, il n'y a pas de signification économique indépendante si la mise en œuvre de ces actes ne génère pas de **profit supplémentaire**, au-delà de celui que procure l'utilisation licite de l'œuvre. [source](https://www.ippt.eu/items/ippt20120117) Un service **payant** dont toute la valeur vient du traitement de la case risque d'être vu comme ce « profit supplémentaire ». `[hypothèse]`
- **Conséquences pour la conception** `[hypothèse]` :
  - suppression automatique et immédiate de la copie, sans aucune intervention humaine (donc pas de vérification manuelle des cases par Grégory) ;
  - **conservation zéro chez le fournisseur**, sans quoi la copie n'est plus transitoire.

**(ii) La fouille de textes et de données (CPI, L122-5-3 ; directive 2019/790, art. 4).**
- La fouille, c'est « toute technique d'analyse automatisée » visant à en dégager des informations. [source](https://numeum.fr/wp-content/uploads/2025/03/Numeum20-20La20PI20aCC8020l27heure20de20l27IA20geCC81neCC81rative20-20juin202024.pdf.pdf) Extraire la géométrie d'une case pourrait entrer dans cette définition.
- En Allemagne, la cour d'appel de Hambourg a jugé qu'**analyser** une image pour en tirer des informations relevait de cette exception, mais dans le cas d'une association de recherche. [source](https://www.technologyslegaledge.com/2025/12/robert-kneschke-v-laion-judgment-of-10-december-2025-ref-5-u-104-24/) Ce n'est pas définitif : un pourvoi devant la Cour fédérale est autorisé. [source](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/ai-training-copyright-part-2-text-and-data-mining-under-court-scrutiny-102mebl)
- **Le point qui coince** : l'exception commerciale tombe si l'ayant droit s'y est opposé (opt-out).
  - En France, le Syndicat national de l'édition a diffusé dès mai 2024 une clause type d'opposition pour ses éditeurs [source](https://www.dalloz-actualite.fr/flash/sne-diffuse-une-clause-type-d-opposition-l-utilisation-des-contenus-par-ia).
  - La SGDL tient une base, lisible par machine, des œuvres interdites à la fouille. [source](https://www.livreshebdo.fr/article/droit-dauteur-la-sgdl-lance-un-outil-d-opt-out-gratuit-et-universel)
  - `[hypothèse]` Beaucoup d'éditions françaises de manga portent probablement une opposition, et l'exception est alors fermée. Il faudrait le vérifier sur les achevés d'imprimer de Glénat, Kana, Pika…
- De plus, l'analyse sert ici à **refaire** l'œuvre, pas seulement à en tirer des tendances. `[hypothèse]` C'est loin de l'esprit de l'exception.

**(iii) La copie privée de l'utilisateur, avec le service comme simple outil.** Les affaires VCAST (Union européenne) et 自炊代行 (Japon) disent l'inverse : un service qui fait la copie pour ses clients n'est pas couvert par leur copie privée (recherche 3, §3).

**Verdict sur A2** `[hypothèse]` : défendable dans le meilleur des cas, jamais garanti. **C'est la question n° 1 pour l'avocat.**

### 4. A3 : ce qui sort de l'analyse — plutôt de l'information que de l'œuvre

- Il n'y a reproduction partielle que si les éléments repris **expriment la création intellectuelle de l'auteur** (Infopaq ; recherche 3, §3c).
- Ce que produit le service :
  - des points et des mesures ;
  - des tracés de construction **nouveaux** (cercles, axes, cylindres) ;
  - des zones grossières (polygones) ;
  - des consignes écrites.

  Le trait de l'auteur n'en fait pas partie : il n'est reconstitué que sur le téléphone, à partir de la copie de l'utilisateur. « Les idées sont de libre parcours », et le style n'est pas protégé. `[hypothèse]` Le risque est faible.
- **Responsabilité d'outil** :
  - En France, le délit spécial vise le fait d'éditer ou de diffuser un logiciel **« manifestement destiné à la mise à disposition du public non autorisée »** d'œuvres, ou d'inciter à son usage. [source](https://rm.coe.int/cpintellartl335-2/16808e9364) Le service ne met rien à disposition du public : `[hypothèse]` il est hors de ce texte.
  - En responsabilité civile générale, il faut une faute qui facilite une contrefaçon. Si l'usage final reste une copie privée licite, il n'y a pas de contrefaçon à faciliter. `[hypothèse]`
  - Tout le dispositif repose donc sur le fait que **l'usage final reste privé**. D'où les no-gos : pas de galerie, pas de partage, pas d'incitation à publier.

### 5. A6 : la réutilisation des analyses (H23)

- Le service garde uniquement l'analyse, c'est-à-dire de la géométrie et du texte, liée à une empreinte perceptive de l'image (pHash). Il ne garde jamais l'image.
- Selon le §4, `[hypothèse]` ces données ne reproduisent pas l'expression de l'auteur.
- **Ce qui reste fragile** : la base devient une collection de « modes d'emploi » rattachés à des œuvres identifiables. Ça ressemble aux guides « comment dessiner X », sans le dessin.
- C'est à faire valider **avant** de construire le cache. `[hypothèse]` Risque faible à moyen.

### 6. A7 et A8 : vendre et faire connaître le service

- **Le parasitisme** `[hypothèse, pas de source spécifique ici]` : même sans contrefaçon, le droit français sanctionne le fait de tirer profit de la notoriété ou des investissements d'autrui sans contrepartie. Un service payant dont l'attrait repose sur des séries célèbres y est exposé, surtout s'il les met en avant. → C'est une question pour l'avocat, et ça impose une communication neutre.
- **Les marques** :
  - Les noms de séries sont des marques : Dragon Ball figure parmi les marques de la culture populaire régulièrement rencontrées. [source](https://ecta.org/ECTA/documents/Basire20235256.pdf)
  - Le droit européen autorise l'usage d'une marque d'autrui pour désigner ses produits (usage dit « référentiel »), mais seulement selon les « usages honnêtes ». [source](https://link.springer.com/10.1007/s40319-022-01182-x)
  - → `[hypothèse]` Aucun nom de série ni de personnage dans la marque, les publicités ou le référencement. L'utilisateur, lui, choisit librement sa case.
- **Le climat chez les ayants droit** :
  - Le 31 octobre 2025, Shueisha s'est engagé à prendre des **« mesures appropriées et strictes »** contre toute atteinte à ses œuvres, **qu'une IA générative soit utilisée ou non**. [source](https://essential-japan.com/news/one-piece-and-dragon-ball-publisher-shueisha-accuses-ai-users-of-trampling-the-dignity-of-authors/)
  - 17 autres éditeurs, dont Kodansha, ont publié le même jour une déclaration commune. [source](https://essential-japan.com/news/one-piece-and-dragon-ball-publisher-shueisha-accuses-ai-users-of-trampling-the-dignity-of-authors/) Elle estime qu'un système d'opt-out **mène en lui-même à la contrefaçon**, parce qu'il renverse le principe de l'autorisation préalable. [source](https://essential-japan.com/news/japans-top-anime-and-manga-publishers-issue-joint-statement-on-gen-ai)
  - → `[hypothèse]` Il faut s'attendre à une réaction rapide, même si le droit est en notre faveur. Le service doit être **visiblement non génératif**, et ne jamais entraîner de modèle sur les cases.
- **Un contrepoint** : Shueisha propose lui-même la copie d'entraînement sur ses contenus, dans JUMP PAINT (recherche 8, §3). La pratique n'est pas mal vue. C'est l'exploitation non autorisée qui l'est.

### 7. Le fournisseur d'IA

- Les conditions d'Anthropic interdisent d'utiliser le service pour enfreindre des droits de propriété intellectuelle (recherche 8, §3). Qu'un modèle accepte la tâche ne rend pas l'usage licite. Qu'il refuse ne le rend pas illicite (H21).
- **Données personnelles** :
  - Le contrat de traitement d'Anthropic intègre les clauses contractuelles types de la Commission européenne de 2021. [source](https://sonomos.ai/blog/claude-dpa-explained-2026/index.md)
  - Les sources se contredisent sur sa certification au Data Privacy Framework : l'une la dit inexistante [source](https://www.heuking.de/en/news-events/newsletter-articles/detail/anthropic-claude-in-the-enterprise-data-protection-and-compliance-requirements-for-the-use-of-generative-ai.html), une autre la dit active [source](https://companyscope.io/vendors/anthropic). → À vérifier sur le registre officiel.
  - Les cases contiennent rarement des données personnelles. Le compte et le paiement, eux, en contiennent.

### 8. Les obligations de conformité, certaines et faisables

| Règle | Ce qu'elle impose au service | Source |
|---|---|---|
| **AI Act, art. 50(2)** (applicable depuis le 2 août 2026) | Les fournisseurs de systèmes d'IA qui génèrent du **texte** synthétique doivent marquer leurs sorties dans un format lisible par machine. [source](https://digital-strategy.ec.europa.eu/de/node/17084) L'exception vise seulement l'assistance à l'édition courante, comme la correction grammaticale. [source](https://artificialintelligenceact.eu/transparency-rules-article-50/) → `[hypothèse]` Les consignes générées doivent être marquées (métadonnées) et signalées. | Commission européenne |
| **Droit de rétractation** pour un contenu numérique sans support | Pas de rétractation seulement si l'exécution a commencé avec l'**accord préalable exprès** du consommateur, **et** s'il a reconnu perdre ce droit. [source](https://guichet.public.lu/dam-assets/catalogue-pdf/citoyens/citoyennete/protection-consommateur/contrat-distance/conclusion-contrat-distance/contrat-pas-retractation.pdf) → Une case à cocher au moment du paiement et une confirmation sur un support durable. | C. conso., L221-28, 13° |
| Information précontractuelle | Dire si le consommateur a droit ou non à la rétractation pour les contenus numériques. [source](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044133347) | C. conso. |
| Garantie de conformité du contenu numérique `[hypothèse, à préciser]` | Une analyse ratée doit être refaite ou remboursée. | Directive 2019/770 |
| Mentions légales, conditions générales de vente, médiateur de la consommation `[hypothèse, obligations courantes]` | À rédiger avant la première vente | LCEN, C. conso. |
| RGPD | Politique de confidentialité, minimisation (aucune image stockée), contrat de traitement avec le fournisseur, et pas d'usage des données pour entraîner un modèle | §7 |
| Mineurs | `[hypothèse]` La vente est réservée aux majeurs, ou passe par un parent. Ça simplifie aussi H15. | Recherches 3 et 4 |

### 9. Le paysage bouge

- **Union européenne** : l'avocat général de la CJUE a rendu le 3 novembre 2026 ses conclusions dans *Like Company*. C'est la première affaire sur l'IA générative devant la Cour. Elle porte sur la question de savoir si un chatbot qui récupère et réutilise une publication de presse fait une « reproduction ». [source](https://curia.europa.eu/site/jcms/p1_1000088866/en/opinion-case-c-250/s.gif) L'arrêt est attendu.
- **France** : une proposition de loi instaurant une **présomption d'exploitation** des contenus culturels par les fournisseurs d'IA est en discussion. [source](https://www.assemblee-nationale.fr/dyn/17/amendements/2864/AN/37)
- **Japon** : l'article 30-4 autorise l'analyse de données pour un but de « non-jouissance », mais il **ne s'applique plus quand un but de jouissance coexiste** avec ce but. [source](https://www.ibanet.org/Japans-AI-training-exception) Aider quelqu'un à refaire un dessin qu'il aime ressemble fort à une jouissance. `[hypothèse]` Ce n'est pas un appui.

### 10. Synthèse : ce qu'on peut déjà répondre `[hypothèses à valider]`

| Élément | Niveau de risque | Pourquoi |
|---|---|---|
| L'utilisateur dessine chez lui une case achetée | **Faible** | Copie privée, source licite |
| Les étapes composées sur le téléphone, à partir de sa copie | **Faible** | Même logique, l'outil est chez lui |
| Ce que produit l'analyse (géométrie, zones, consignes) | **Faible** | De l'information, pas l'expression de l'auteur |
| **La case envoyée au serveur pour l'analyse** | **Moyen, incertain** | Reproduction provisoire fragile (service payant), fouille fermée par l'opt-out, VCAST |
| Réutiliser les analyses (cache) | **Faible à moyen** | Des données sans expression, mais rattachées à des œuvres |
| Vendre un service bâti sur des séries célèbres | **Moyen** | Parasitisme, climat hostile des éditeurs japonais |
| Noms et images de séries dans la communication | **Élevé** | Marques, parasitisme, contrefaçon |
| Catalogue de cases, galerie, images générées, entraînement sur les cases | **Élevé** | Recherche 3, §9 |

**Ce que la conception peut déjà faire pour réduire le risque** :
- Pas de stockage, suppression automatique, **conservation zéro** chez le fournisseur.
- Aucun accès humain aux cases.
- Les étapes composées sur le téléphone.
- Aucune case dans l'appli ni dans la communication.
- Des conditions générales qui exigent une source licite et un usage privé, et qui réservent le service aux adultes.
- Un contact pour les ayants droit, avec retrait sur demande.
- Pas d'entraînement de modèle.
- Le marquage des sorties de l'IA.
- La conformité au droit de la consommation.

**Les architectures qui réduisent le risque à la source** :

| Architecture | Effet sur le risque | Coût |
|---|---|---|
| **IA sur le téléphone** (architecture E) | Aucune copie par le service | Pas encore faisable en qualité (recherche 5) |
| **L'utilisateur utilise son propre compte d'IA** (clé d'API personnelle) | Le service ne copie rien ; l'utilisateur envoie sa case à son fournisseur | Expérience moins simple pour le grand public, et c'est l'utilisateur qui paie |
| **Contenus sous licence** (partenariat avec un éditeur ou un outil) | Règle le droit et le refus des modèles | Négociation |
| **Images qui ne posent pas la question** (dessins de l'utilisateur, œuvres libres) | Règle presque tout | Ce n'est plus le produit voulu |

### 11. Questions précises à poser à l'avocat

1. La copie de la case sur le serveur, supprimée automatiquement et non conservée chez le fournisseur, relève-t-elle de la reproduction provisoire (L122-5, 6°) **alors que le service est payant** ? Comment tester la « signification économique indépendante » ?
2. L'analyse peut-elle relever de la fouille (L122-5-3) ? Quel est l'effet d'une opposition imprimée dans les mangas français ?
3. La géométrie, les zones et les consignes produites sont-elles une reproduction ou une adaptation des œuvres ?
4. Le service peut-il être poursuivi pour avoir facilité les copies privées de ses utilisateurs (contrefaçon, responsabilité civile) ?
5. Peut-on conserver et réutiliser des analyses liées à des empreintes d'images (H23) ?
6. Y a-t-il un risque de parasitisme ? Quelles limites dans la communication et le nommage ?
7. L'architecture « clé d'API de l'utilisateur » déplace-t-elle réellement la responsabilité ?
8. Conditions générales de vente, conditions d'utilisation, procédure de retrait : quelles clauses ?
9. AI Act, art. 50(2) : nos consignes sont-elles concernées, et sous quelle forme les marquer ?
10. Faut-il prévenir ou consulter les éditeurs avant de lancer le service ?

## Mise à jour du registre (recherche 9)

| # | Avant | Après |
|---|---|---|
| H14 (droit de l'architecture D) | Ouverte, plus exigeante | **Précisée** : la copie sur le serveur est le maillon faible. La reproduction provisoire est fragile parce que le service est payant ; la fouille est fermée par les oppositions ; VCAST. La sortie de l'analyse et les copies de l'utilisateur sont à faible risque. |
| H23 (cache des analyses) | Ouverte | **Faible à moyen** `[hypothèse]` : des données sans expression, à valider avant de construire |
| **H24 (nouvelle)** : vendre un service bâti sur la notoriété de séries célèbres n'expose pas au parasitisme si la communication reste neutre | — | **Ouverte, question pour l'avocat** |
| **H25 (nouvelle)** : la conformité (AI Act art. 50(2), droit de la consommation, RGPD) tient dans l'appétit | — | **Plausible** : des obligations connues et outillées |

---

## Recherche 10 — Refaçonner avec 5 à 8 h par semaine et moins de 100 € (2026-11-30)

- **Demande** `[dit 2026-11-30]` : refaçonner après le verdict du critique sur la v3, avec des recherches complètes et des réflexions approfondies, en gardant l'envie du pitch v3 (un service web payant pour adultes).
- **Ce que Grégory a précisé** `[dit 2026-11-30]` :
  - budget « moins de 100 € clairement, voire encore moins », en utilisant si possible son abonnement Claude à 20 € par mois ;
  - premier appétit de **6 semaines** ;
  - **pas encore de statut** pour encaisser ;
  - son audience @LeDevNovice peut servir, mais « ne clairement pas le prendre pour argent comptant comme un vrai catalyseur ».

### 1. Ce que l'abonnement Claude permet, et ce qu'il interdit

| Question | Réponse | Source |
|---|---|---|
| Le forfait Pro inclut-il Claude Code et Opus ? | Oui. Pro coûte 20 $ par mois en mensuel et comprend Claude Code et Opus. | [source](https://claude.com/pricing) |
| Quelles limites ? | Une limite par fenêtre de 5 heures et une limite par semaine, partagées entre Claude et Claude Code. | [source](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan) |
| Peut-on lancer l'analyse par script (`claude -p`, SDK d'agent) avec l'abonnement ? | Oui pour soi : ces usages puisent dans les limites de l'abonnement. Le crédit mensuel dédié au SDK, prévu un temps, est suspendu. | [source](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-plan) |
| Peut-on servir des clients avec l'abonnement ? | **Non.** Hors clé d'API, l'accès automatisé (bot, script) n'est permis que si Anthropic l'autorise explicitement, et les CGU interdisent de revendre les services. Un développeur qui construit un produit doit utiliser une clé d'API. | [source](https://www.anthropic.com/legal/consumer-terms?swcfpc=1), [source](https://www.anthropic.com/legal/consumer-terms?like=1), [source](https://code.claude.com/docs/en/legal-and-compliance) |
| Peut-on faire tourner Claude Code dans un service, aux frais du développeur ? | **Non**, sauf accord : faire tourner Claude Code dans un produit (par exemple dans des bacs à sable hébergés) interdit de payer, revendre ou intermédier l'usage de Claude pour le compte des utilisateurs finaux. Chacun doit s'authentifier avec ses propres identifiants (clé d'API ou abonnement Claude). | [source](https://code.claude.com/docs/en/legal-and-compliance) |
| Un utilisateur peut-il utiliser **son propre** abonnement Claude dans Claude Code ? | Oui, explicitement, y compris quand une plateforme héberge Claude Code. | [source](https://code.claude.com/docs/en/legal-and-compliance) |
| Un utilisateur peut-il charger un *skill* dans l'appli Claude ? | Oui. Les skills personnalisés (dossier zip) se chargent sur les forfaits payants, avec l'exécution de code activée. Sur claude.ai, l'environnement peut installer des paquets PyPI et npm. | [source](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview), [source](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) |

**Conséquences** `[hypothèse]` :
1. **Le premier appétit peut se faire à coût nul** : Grégory lance lui-même les analyses dans son Claude Code, sur ses propres cases, pour son étude. C'est un usage individuel ordinaire. La limite à surveiller, ce sont les fenêtres de 5 heures et la semaine : une analyse comme Itachi (environ 317 000 tokens) risque d'en consommer une grande partie.
2. **Le coût réel se mesure sans payer** : les journaux de session de Claude Code contiennent le décompte des tokens. Il suffit de les multiplier par le prix d'API d'Opus 5.5 (recherche 8).
3. **Le service payant de la v3 ne peut pas reposer sur Claude Code exécuté pour les clients** (piège 1 de la v3). Il lui faut une boucle d'agent écrite directement sur l'API (outils à soi : recadrer, quadriller, superposer, mesurer, vérifier), ou un accord d'Anthropic. C'est du travail en plus pour l'appétit suivant.
4. **Une autre forme de produit apparaît : le « kit »**, le même travail livré comme un skill que l'utilisateur fait tourner **dans son propre Claude**.
   - **Juridiquement**, c'est l'utilisateur qui copie sa case avec son outil, pour son usage privé : le maillon faible de la recherche 9 (la copie sur le serveur) disparaît.
   - **Économiquement**, l'IA ne coûte rien à Grégory ; il vend un logiciel, pas un traitement d'œuvres.
   - **Limites** : il faut un abonnement Claude payant, le cœur du public manga n'en a pas, et chaque analyse consomme les limites de l'utilisateur.
   - **Ce qui n'est pas vérifié** : que le skill marche dans l'appli Claude (paquets, nombre d'appels d'outils, refus du modèle).

### 2. Vendre : le statut et l'emploi salarié

- **Le contrat de travail** :
  - Un employeur ne peut pas opposer une clause d'exclusivité pendant un an au salarié qui crée ou reprend une entreprise. [source](https://www.entreprises.cci-paris-idf.fr/fiches-pratiques/le-salarie-peut-il-etre-empeche-dentreprendre)
  - L'obligation de loyauté envers l'employeur demeure. [source](https://bpifrance-creation.fr/clause-dexclusivite)
  - Sans clause d'exclusivité, un salarié peut créer une entreprise qui ne concurrence pas son employeur, sans autorisation ni même information. [source](https://www.editions-tissot.fr/actualite/droit-du-travail/mon-salarie-souhaite-creer-une-auto-entreprise-en-parallele-de-son-activite-en-a-t-il-le-droit)
  - → `[hypothèse]` H29 est **plausible** : un service de dessin ne concurrence pas une plateforme d'intégration. Il reste à relire son contrat, et à ne rien faire sur le temps ni avec le matériel d'Apizr.
- **Les cotisations en micro-entreprise (2026)** :
  - 21,2 % du chiffre d'affaires pour les prestations de services commerciales (BIC), 25,6 % pour les autres prestations de services (BNC). [source](https://www.legisocial.fr/reperes-sociaux/cotisations-sociales-auto-entrepreneurs-2026.html)
  - Un service numérique vendu en ligne peut relever de l'une ou de l'autre `[hypothèse, à faire préciser à l'Urssaf]`. Le calcul prend le cas le plus coûteux, 25,6 %.
- **La TVA** : sous la franchise en base, une micro-entreprise ne facture pas de TVA tant que son chiffre d'affaires de services reste sous 37 500 € (seuil majoré de 41 250 €). [source](https://www.impots.gouv.fr/portail/professionnel/questions/en-tant-que-micro-entrepreneur-puis-je-etre-redevable-de-la-tva) Le calcul de la v3 retirait 20 % de TVA : à ce niveau de chiffre d'affaires, il n'y en a pas `[hypothèse : cas des ventes à des particuliers d'autres pays de l'UE à vérifier]`.
- **Le médiateur de la consommation** :
  - Il est obligatoire dès qu'on vend à des particuliers, même en micro-entreprise. [source](https://copeps.fr/actualites/mediateur-consommation-auto-entrepreneur/)
  - L'adhésion commence autour de 25 € HT pour 3 ans. [source](https://copeps.fr/actualites/mediateur-obligatoire-auto-entrepreneur/) L'absence d'adhésion expose à une amende de 3 000 € pour un entrepreneur individuel. [source](https://entreprendre.service-public.gouv.fr/vosdroits/F33338?profil=tout)
- **Les remboursements** : Stripe ne rend pas ses frais de traitement quand un paiement est remboursé. [source](https://docs.stripe.com/refunds)

### 3. Les seuils économiques corrigés (constats 11 et 12 du critique)

Prix 9,99 €, en franchise de TVA, Stripe à 1,5 % + 0,25 € (0,40 €), cotisations de 25,6 %, 1 $ ≈ 0,93 €. Une analyse ratée ou refusée est remboursée, mais son coût d'IA et les frais Stripe sont perdus.

| Taux d'échec (r) | Net par vente réussie | **Coût d'analyse maximal à l'équilibre** |
|---|---|---|
| 0 % | 7,03 € | 7,56 $ |
| **10 %** | 7,03 € | **6,76 $** |
| 20 % | 7,03 € | 5,96 $ |

- Avec 21,2 % de cotisations (BIC), on gagne environ 0,40 $ par vente (7,19 $ à 10 % d'échec).
- **Seuil retenu pour la suite : 6,7 $ par analyse** (25,6 % de cotisations, 10 % d'échec), et une **cible de rentabilité de 4,5 $** (environ +2 € par vente).
- Le coût mesuré sur Itachi (environ 9 $) est **au-dessus** de ce seuil.
- Frais fixes à prévoir pour un service ouvert : le médiateur (environ 10 à 80 € par an), un nom de domaine (environ 10 € par an) `[hypothèse]`, et l'avocat.

### 4. Mesurer la demande sans encaisser : la « fausse porte »

- **Le principe** : une page présente l'offre avec son prix et un bouton « Commander ». Le visiteur qui clique apprend que ce n'est pas encore ouvert et peut laisser son e-mail. On mesure le comportement, pas l'opinion. [source](https://amplitude.com/explore/experiment/fake-door-testing)
- **L'éthique** : c'est acceptable si on le dit honnêtement et tout de suite, et si on offre une vraie suite (une liste d'attente) plutôt qu'une impasse. [source](https://www.questionpro.com/blog/fake-door-test/) Un visiteur qui se sent trompé peut perdre confiance. [source](https://amplitude.com/explore/experiment/fake-door-testing)
- **La force du signal dépend de ce que ça coûte au visiteur** :
  - Une liste d'attente est un signal faible : s'inscrire ne coûte presque rien, donc ça mesure surtout la curiosité. [source](https://echai.ventures/startingup/validate-idea/is-a-waitlist-with-a-lot-of-signups-actual-proof-of-demand)
  - Un barème courant distingue trois niveaux de signal : « prévenez-moi » (faible), « e-mail avec des précisions » (moyen), « carte ou prépaiement » (fort). Sous 2 % de conversion, ce n'est que du bruit. Au niveau « e-mail avec précisions », 5 à 15 % est un vrai signal. [source](https://hub.causo.ai/guides/fake-door-smoke-testing-validate-demand-2026)
  - Il vaut mieux 5 % sur 200 visiteurs ciblés que 0,4 % sur 20 000. [source](https://preuve.ai/blog/fake-door-test.md)
- **Ce qu'on peut faire ici** `[hypothèse]` : le niveau « e-mail avec précisions ».
  - Le visiteur clique sur « Commander, 9,99 € », puis apprend honnêtement que ce n'est pas ouvert.
  - Il peut laisser son e-mail, la case qu'il voudrait (série, scène), le prix qu'il accepte, s'il a un abonnement à une IA, et s'il accepte un échange de 20 minutes.
  - Le niveau fort (carte bancaire) demande un statut : ce sera pour l'appétit suivant.
- **Mesure sans cookie** : GoatCounter est gratuit pour un usage raisonnable et ne suit pas les données personnelles. [source](https://goatcounter.com/) Il ne demande pas de bandeau de consentement RGPD. [source](https://github.com/anarcat/goatcounter)

### 5. Trouver des visiteurs ciblés

- **Reddit** : la plateforme n'interdit pas l'autopromotion en soi. Chaque sous-forum fixe ses règles, et la règle officielle est de 90 % de participation pour au plus 10 % d'autopromotion, en annonçant son lien avec le produit. [source](https://redship.io/blog/reddit-self-promotion-rules.md)
  - Certains sous-forums d'art sont stricts : r/Art bannit en plus les contenus générés par IA. [source](https://r.datuan.dev/r/Art/wiki/rules/)
  - r/arthelp accepte les demandes de critique et de conseil. [source](https://redlib.ssps.io/r/arthelp/hot)
- `[hypothèse]` La voie honnête est un message de **retour d'expérience**, sans lien commercial en tête : « j'ai construit un outil qui décompose une case en étapes de construction, voici un exemple, est-ce que ça vous servirait ? ». Il ne contient aucune case protégée, le lien est annoncé, et on le poste dans 3 ou 4 communautés dont on lit les règles avant (sous-forums d'apprentissage du dessin, serveurs Discord francophones de dessin manga). L'audience de Grégory est comptée à part `[dit 2026-11-30]`.

### 6. Un exemple montrable sans manga protégé

- **Pepper&Carrot**, la bande dessinée en ligne de David Revoy, est sous licence CC BY 4.0. [source](https://opengameart.org/node/80500) Ses sources (fichiers Krita en calques) sont publiées. [source](https://www.peppercarrot.com/en/about/) Des planches de traits des personnages existent. [source](https://opengameart.org/node/74802)
- `[hypothèse]` Une case de Pepper&Carrot, réduite à ses **traits** en noir et blanc, peut servir d'exemple public de pas-à-pas, avec attribution, sans laisser entendre que l'auteur soutient le projet. C'est un style influencé par le manga, pas un manga : l'exemple montre la méthode, pas la promesse exacte (critique, constat 19).

### 7. La composition dans le navigateur (H26)

- La roue opencv-python pour Pyodide pèse environ 11 Mo. [source](https://anaconda.org/channels/pyodide/packages/opencv-python/files)
- Un premier chargement de Pyodide demandait 6,4 Mo et 4 à 5 s d'initialisation (chiffre ancien), et le code Python y tourne 3 à 5 fois plus lentement qu'en natif. [source](https://pyodide-ryanking13.readthedocs.io/en/stable/project/roadmap.html) [source](https://pyodide-ryanking13.readthedocs.io/en/latest/project/roadmap.html)
- → `[hypothèse]` C'est jouable sur PC. C'est incertain sur un téléphone de milieu de gamme en données mobiles. Un essai de 2 h tranche la question.

### Ce qu'on en retire

1. **Le premier appétit devient une preuve à coût nul** :
   - la qualité et le coût, mesurés avec l'abonnement de Grégory, sur des cases qu'il possède ;
   - la demande, mesurée par une fausse porte de niveau « e-mail avec précisions » ;
   - le dessin de Goku v2, qui devient un vrai portail.
2. **Le service payant de la v3 reste la cible**, mais l'appétit suivant devra écrire sa propre boucle d'agent sur l'API (on ne fait pas tourner Claude Code pour les clients), viser **6,7 $** par analyse pour l'équilibre et 4,5 $ pour la rentabilité, et passer par la micro-entreprise, le médiateur et l'avocat.
3. **Une variante à mesurer pendant la preuve** : le « kit » dans le propre Claude de l'utilisateur. C'est le plus sûr juridiquement et économiquement, mais pour un public plus étroit.

## Mise à jour du registre (recherche 10)

| # | Avant | Après |
|---|---|---|
| H19 (coût) | Seuils de la v3 : équilibre à 8,5 $ | **Seuils corrigés** : équilibre à 6,7 $ (cotisations de 25,6 %, franchise de TVA, 10 % d'échec remboursés), rentabilité à 4,5 $ |
| H27 (boucle hors de Claude Code) | Ouverte | **Précisée** : pour la preuve, Claude Code sur l'abonnement de Grégory, autorisé pour son usage. Pour un service, il faut une boucle écrite sur l'API : on ne fait pas tourner Claude Code pour le compte des clients. |
| H29 (statut, contrat) | Ouverte | **Plausible** : une clause d'exclusivité ne peut pas être opposée pendant un an à un salarié qui crée une entreprise ; reste la loyauté. Contrat à relire ; micro-entreprise à créer seulement au début de l'appétit 2. |
| **H30 (nouvelle)** : le « kit » (skill) tourne dans l'appli Claude d'un utilisateur Pro et produit le pas-à-pas d'une case, sans refus, dans les limites d'usage | — | **Ouverte** : essai de 2 h dans l'appétit 1 |
| **H31 (nouvelle)** : une fausse porte de niveau « e-mail avec précisions » atteint au moins 5 % de conversion sur au moins 200 visiteurs ciblés | — | **Ouverte** : c'est le portail de demande de l'appétit 1 |
