# Formes de vente et de livraison d'un pas-à-pas de dessin personnalisé par IA (à partir d'une case de manga)

Date des recherches : 2 décembre 2026. Légende : **[Fait]** = sourcé ; **[Opinion]** = jugement du chercheur ou d'une source intéressée. Les chiffres anciens sont datés. Beaucoup de sources sur les frais sont des blogs tiers (calculateurs, concurrents) : c'est signalé à chaque fois.

## Option A — Service « fait pour vous » (dépôt + paiement + livraison automatisée)

### Takeaway
Il existe un marché établi de produits artistiques personnalisés « à partir de votre photo » (peinture au numéro, grilles de point de croix, coloriages, portraits). On le trouve surtout sur Etsy, Fiverr et des boutiques Shopify. Les prix vont d'environ 8 à 50 $ pour le numérique, avec des délais allant de quelques heures à plusieurs jours. Je n'ai trouvé **aucun service qui vend un pas-à-pas de dessin fidèle à partir d'une image imposée**. Pour un développeur seul, c'est la forme la plus rapide et la moins chère à mettre en ligne (paiement Stripe à 1,5 % + 0,25 €), mais aussi celle où il faut créer toute la visibilité soi-même.

### Cited Findings
- **[Fait]** Sur Etsy, des boutiques vendent des peintures au numéro personnalisées d'après la photo du client. Une annonce « Star Seller » demande d'envoyer l'image par la messagerie Etsy et affiche une note moyenne de 4,8 ou plus. La boutique hellopaintart compte 24 ventes et existe depuis 2025. — [Etsy hellopaintart](https://www.etsy.com/shop/hellopaintart), [annonce Etsy](https://www.etsy.com/listing/4377998069)
- **[Fait]** Modèle numérique semi-manuel sur Etsy : l'acheteur dépose sa photo sur Google Drive et envoie le lien par message. Il reçoit 3 propositions, puis un set de peinture au numéro pour Procreate. — [annonce Etsy Procreate](https://www.etsy.com/listing/4549058125/)
- **[Fait]** Prix relevés : un kit PDF « color by number » de portrait d'animal à 11,21 $ (prix soldé), un kit physique de peinture au numéro personnalisé à 27,99 $ (prix soldé), une « cartoonification » de photo par IA à 8,29 $. — [Etsy PDF](https://www.etsy.com/listing/4332690210/), [Etsy cartoonify](https://www.etsy.com/uk/listing/1523302652/cartoonify-my-photo-ai-customized)
- **[Fait]** Livre de coloriage personnalisé sur Etsy : 7 pages tirées des photos du client par livre, et chaque page supplémentaire coûte 6 $. — résumé de recherche sur [ShopColorMeYours](https://www.etsy.com/shop/ShopColorMeYours) (prix non vérifié sur la page)
- **[Fait]** Point de croix d'après photo : une boutique Etsy convertit une image en petite grille pour 20 €. Elle affiche 28 801 ventes, mais ce total couvre toutes ses annonces. Sur Fiverr, les grilles personnalisées coûtent environ 50 à 100 $. — [Etsy crossstitchnerd](https://etsy.com/shop/crossstitchnerd), [Fiverr civcivstitches](https://fiverr.com/civcivstitches/create-a-custom-cross-stitch-pattern-from-your-idea-or-photo)
- **[Fait]** Avis comme indicateur de demande, hors Etsy : la boutique Shopify paintwithnumber.com affiche 1 759 avis Loox, et PersonalizEverything 385. Un avis client sur Paint Your Numbers reproche un délai trop long entre commande et livraison. — [Loox paintwithnumber](https://loox.io/s/NJW5WIivp_), [Loox PersonalizEverything](https://loox.io/s/N1-oGNDyXY), [Loox Paint Your Numbers](https://loox.io/s/VJZptZElbY?page=2)
- **[Fait]** Fiverr : un coloriage à partir d'une photo coûte jusqu'à 50 $, avec une livraison en 1 jour. Un dessin « anime » personnalisé est cité à 50 $, avec une livraison en 4 jours. — [Fiverr coloriage](https://fiverr.com/debellabaa/turn-your-photos-into-custom-printable-coloring-pages), [Fiverr deshen_adiguna](https://fiverr.com/deshen_adiguna/draw-any-anime-manga-style)
- **[Fait]** Paiement direct par Stripe en France : 1,5 % + 0,25 € par carte européenne standard. Les cartes premium et professionnelles de l'EEE sont facturées 2,8 % selon un calculateur tiers. Payment Links applique le même tarif (aucun tarif propre trouvé). — [Stripe tarifs FR](https://www.stripe.com/fr/pricing/), [Sellfy calculateur Stripe](https://sellfy.com/fr/outils/calculateur-de-frais-stripe/)

### Inferences
- **[Opinion]** Le format observé chez les concurrents (dépôt de l'image, paiement, livraison d'un PDF ou d'un fichier sous 24 à 72 h, parfois après validation humaine) correspond exactement à un service semi-automatisé. Une file de contrôle humain avant envoi est la norme du secteur, pas un défaut.
- **[Opinion]** Prix : 9,99 € se situe dans le bas de la fourchette des produits numériques personnalisés (8 à 20 $ sur Etsy, 50 $ et plus sur Fiverr). On pourrait tester 14,99 à 19,99 € pour les cases chargées, d'autant que le coût de production peut atteindre environ 9 $ par case.
- **Calcul (à partir des frais cités)** : avec Stripe, une vente à 9,99 € coûte environ 0,40 € de frais. La marge reste positive pour une case simple (coût de 1,35 $) mais est quasi nulle ou négative pour une case chargée (environ 9 $). Il faut donc un prix différencié ou un plafond de complexité.

### Gaps
- Je n'ai trouvé aucun concurrent direct qui vend un pas-à-pas de dessin fidèle à partir d'une image fournie par le client. Absence de preuve ≠ preuve d'absence.
- Les nombres de ventes Etsy par annonce personnalisée ne sont pas publics (seulement le total par boutique) ; les pages Etsy refusent l'accès automatisé (erreur 403).

## Option B — Kit ou skill exécuté dans l'abonnement Claude ou ChatGPT de l'acheteur

### Takeaway
La monétisation officielle des GPT par OpenAI, annoncée en janvier 2024, reste floue et non confirmée hors des États-Unis. Je n'ai trouvé aucune place de marché officielle et payante d'Anthropic pour les Skills. Les ventes de prompts rapportent peu (prix plafonnés vers 5 à 7 $). Surtout, seuls 9 % des Français paient un abonnement IA. Cette option ne vise donc qu'une petite minorité de la cible et se copie très facilement. Elle s'accorde mal aussi avec le produit, qui repose sur un moteur Python, pas seulement sur un prompt.

### Cited Findings
- **[Fait, 2024]** À l'ouverture du GPT Store (janvier 2024), OpenAI a annoncé un programme de revenus pour les créateurs de GPT au premier trimestre, d'abord pour les créateurs américains et rémunéré selon l'engagement. — [OpenAI, Introducing the GPT Store](https://openai.com/blog/introducing-the-gpt-store)
- **[Fait / témoignage]** Sur le forum OpenAI, des créateurs hors des États-Unis demandent toujours si le partage de revenus leur sera ouvert. Je n'ai trouvé aucune annonce officielle de 2026. — [Forum OpenAI, builders hors US](https://community.openai.com/t/guidance-for-gpt-store-builders-outside-the-us/1357911), [Forum : monétisation hors du store](https://community.openai.com/t/anyone-actually-figured-out-how-to-monetize-chatgpts-gpt-s-outside-the-official-store/1264095)
- **[Non vérifié, source intéressée]** Un article de DEV Community (2026), lié à un éditeur, avance un gain médian de 47 $ par mois pour un créateur de GPT. — [DEV Community](https://dev.to/uandai/gpt-store-vs-ai-agent-marketplaces-where-developers-actually-earn-money-in-2026-4mhj)
- **[Fait]** Anthropic : le « Claude Marketplace » s'adresse aux entreprises (services et logiciels de partenaires). Un portail permet à tout abonné payant de soumettre un plugin au répertoire, et chaque soumission est scannée. Aucune vente de skill payante n'est confirmée par une source officielle. Un blog non officiel parle d'une commission de 15 %, sans confirmation. — [Anthropic, Claude Marketplace](https://claude.com/blog/claude-marketplace), [Mixed News, portail plugins](https://mixed-news.com/en/anthropic-claude-directory-plugin-submission-portal-safety-scan/), [Ryan Doser, état des lieux 2026](https://ryandoser.com/claude-skills-marketplace/)
- **[Fait]** PromptBase prélève environ 20 % de commission, avec un seuil de paiement de 30 $. Le programme « Select » de 2026 inclut par défaut les prompts de plus de 60 jours vendus 6,99 $ ou moins. Les revenus annoncés par les blogs (100 à 500 $ par mois pour un débutant) ne sont pas vérifiables. — [PromptBase blog Select](https://promptbase.com/blog/promptbase-select-creators), [Medium, gains PromptBase](https://medium.com/@xeni.cypress/promptbase-how-much-you-can-actually-earn-466ad8956dc7)
- **[Fait]** Etsy interdit les lots de prompts IA (« AI prompt bundles »). — [Value Added Resource, 22 oct. 2026](https://www.valueaddedresource.net/etsy-bans-ai-patterns/)
- **[Fait]** France 2026 : selon le Baromètre du numérique (Arcep, Arcom, ANCT), 19 % des utilisateurs d'IA paient un abonnement, soit 9 % de la population. Chez les 18-25 ans, 23 % ont un abonnement payant (étude « Born AI » de Heaven). — [vie-publique.fr, Baromètre du numérique 2026](https://www.vie-publique.fr/en-bref/301989-barometre-du-numerique-2026-48-dutilisateurs-de-lia), [Europe 1, 18-25 ans](https://www.europe1.fr/societe/chatgpt-gemini-claude-70-des-18-25-ans-utilisent-desormais-lia-au-quotidien-963723) (chiffres repris d'un résumé de recherche, page vie-publique non lisible par l'outil)
- **[Fait]** À titre de comparaison : en août 2026, 4,5 % des consommateurs suivis par les panels américains de YipitData payaient ChatGPT, Gemini ou Claude ; au Royaume-Uni, 5,1 % des adultes payaient leur propre abonnement en juin 2026. — [Siècle Digital, 25 juin 2026](https://siecledigital.fr/2026/06/25/les-utilisateurs-prets-a-payer-pour-une-ia-choisissent-de-plus-en-plus-claude-plutot-que-chatgpt/)

### Inferences
- **[Opinion]** Le produit tient son exactitude du moteur Python (couverture de 100 % de l'encre, mesures). Un skill ou un GPT exécuté chez l'acheteur devrait embarquer ce code, ce qui revient à le donner (copie immédiate). Sinon il ne livrerait qu'une approximation par prompt, et la promesse de fidélité serait perdue. Le contrôle qualité deviendrait nul : le résultat dépendrait du modèle et de l'offre de l'acheteur.
- **[Opinion]** Le coût marginal serait nul pour le vendeur, mais la cible solvable (abonnés payants, environ 9 à 23 % selon l'âge) et l'absence de canal officiel de paiement en Europe rendent une première vente en 8 semaines peu probable.

### Gaps
- Je n'ai trouvé aucune donnée fiable sur le nombre d'acheteurs de « kits » Claude Skills ou de GPT payants, ni de taux de piratage mesuré.
- Les conditions 2026 du programme de revenus des GPT restent inconnues (aucune source officielle récente).

## Option C — Application mobile ou web avec crédits in-app

### Takeaway
Le segment « photo → tutoriel de dessin ou calque AR » existe déjà et compte beaucoup d'acteurs (Sketchar, Da Vinci Eye, DrawAI, Sketch Tutor, Drawlio, DrawX…). Ils vendent surtout par abonnement hebdomadaire ou annuel, de 7,99 $ par semaine à 70-80 $ par an. Dans l'UE, Apple prélève 15 % pour les petits développeurs depuis le 1er octobre 2026. Une application native en 8 semaines, avec revue en boutique et compte développeur payant, dépasse probablement le cadre (temps et budget de 100 €).

### Cited Findings
- **[Fait]** Sketchar : téléchargement gratuit et abonnements à 7,99 $ par semaine, 14,99 $ par mois ou 69,99 $ par an (79,99 $ par an et 149,99 $ à vie selon d'autres relevés). La note est d'environ 4,2-4,3/5 sur 9 400 à 12 100 avis. L'application annonce plus de 550 leçons « basées sur des personnages que vous aimez » et combine AR et IA. Des utilisateurs jugent l'abonnement trop cher. — [App Store Sketchar](https://apps.apple.com/us/app/sketchar-learn-how-to-draw-it/id1221482822?uo=2), [AppAdvice](https://appadvice.com/app/sketchar-ar-drawing-app/1221482822), [AppGoblin](https://appgoblin.info/apps/1221482822)
- **[Fait, marketing non vérifié]** Plusieurs applications 2025-2026 promettent de transformer une photo en tutoriel pas-à-pas. DrawAI : « Upload a photo, and AI turns it into a clear step-by-step drawing tutorial ». Sketch Tutor : un croquis au crayon découpé en étapes. Da Vinci Eye : « turn ANY photo into a step by step shading drawing lesson ». Drawlio Pro : 7,99 $ par semaine ou 39,99 $ à vie. Il y a aussi « Sketch Steps: AI Loomis Draw », ArtifyAI et DrawX. — [DrawAI](https://apps.apple.com/app/id6755973252), [Sketch Tutor (Product Hunt)](https://www.producthunt.com/products/sketch-tutor-image-to-sketch-tutorial/reviews), [Da Vinci Eye](https://apps.apple.com/app/id1120304868), [Drawlio](https://apps.apple.com/app/id6761795172), [Sketch Steps](https://apps.apple.com/app/id6763632360), [DrawX](https://apps.apple.com/app/id6760111809)
- **[Fait]** Nouvelles conditions d'Apple dans l'UE, annoncées le 18 août 2026 et en vigueur depuis le 1er octobre 2026 : achats in-app à 15 % pour les membres du Small Business Program (au lieu de 26 %). Un paiement redirigé vers un site externe est facturé 15 %, ou 10 % dans les programmes. Les marketplaces alternatives et la distribution web paient une Core Technology Commission de 5 %. — [Apple Newsroom, août 2026](https://apple.com/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union), [MacRumors](https://www.macrumors.com/2026/08/18/eu-app-store-fee-change/), [TechCrunch](https://techcrunch.com/2026/08/18/apple-overhauls-its-eu-app-store-fees-loosens-rules-for-alternative-app-stores/)
- **[Contesté]** Des organisations de la société civile qualifient ces conditions d'« inacceptables ». — [Article 19, lettre ouverte](https://www.article19.org/wp-content/uploads/2026/09/Open-letter-Apples-new-EU-business-terms-FINAL.pdf)

### Inferences
- **[Opinion]** Les concurrents produisent surtout des calques ou des croquis génériques et visent des débutants abonnés. Aucun ne promet la fidélité à 100 % de l'encre d'une case de manga. La différenciation est réelle, mais la boutique d'applications est saturée d'« AR drawing » : la visibilité y est coûteuse (publicité, ASO).
- **[Opinion]** Une **web app** (dépôt, paiement Stripe, livraison d'un PDF ou d'une page) évite la commission de 15 % et la revue d'Apple. C'est en pratique l'option A avec une interface : à privilégier sur l'application native dans les contraintes de 8 semaines et 100 €.
- **[Opinion]** Le modèle de crédits par case s'accorde mieux qu'un abonnement avec un coût variable de 1,35 à 9 $ par case.

### Gaps
- Je n'ai pas vérifié le coût 2026 du compte Apple Developer ni de Google Play (historiquement 99 $ par an et 25 $ une fois, chiffres non vérifiés ici).
- Les conditions UE de Google Play (15 % ?) n'ont pas été confirmées par les résultats.
- Je n'ai trouvé aucun chiffre de revenu pour les petites applications « photo → tutoriel ».

## Option D — Distribution sur une place de marché (Etsy, Gumroad, Ko-fi, Fiverr, Patreon)

### Takeaway
Les places de marché apportent de la visibilité contre 5 à 20 % de frais. **Mais Etsy interdit depuis le 22 octobre 2026 les instructions fonctionnelles générées par IA** (« other guides intended to help buyers complete a specific task »). Un pas-à-pas de dessin généré par IA tombe très probablement dans cette catégorie. Etsy devient donc un canal à haut risque de retrait. Fiverr (20 %) et Ko-fi (5 %) restent possibles. Gumroad (10 % + 0,50 $) est simple, mais son statut de Merchant of Record pour la TVA européenne est contesté selon les sources.

### Cited Findings
- **[Fait]** Etsy (annonce du 22 octobre 2026, mise à jour le 7 novembre 2026) interdit les instructions fonctionnelles générées par IA : patrons de tricot, crochet, couture et broderie, recettes, plans, manuels, et « other guides intended to help buyers complete a specific task ». Les instructions doivent être l'œuvre originale du vendeur. L'art numérique généré par IA reste autorisé à condition d'être déclaré. Les lots de prompts restent interdits. Les patrons doivent montrer une photo réelle du résultat ; les grilles (point de croix) en sont exemptées depuis le 7 novembre. Aucune date d'application n'est précisée pour l'interdiction. — [Value Added Resource](https://www.valueaddedresource.net/etsy-bans-ai-patterns/), [Creative Bloq](https://www.creativebloq.com/news/etsys-crackdown-on-ai-slop-is-welcome-but-it-shows-how-far-things-have-slipped), [Crypto Briefing](https://cryptobriefing.com/etsy-bans-ai-generated-recipes-patterns/)
- **[Fait, 2024]** Depuis juillet 2024, les normes de créativité d'Etsy classent les téléchargements numériques et les articles personnalisables dans « designed by ». L'art créé par IA à partir des prompts du vendeur y est autorisé, mais doit être déclaré. — [Etsy Seller Handbook, 9 juill. 2024](https://www.etsy.com/seller-handbook/article/1275449912004), [TechCrunch 2024](https://techcrunch.com/2024/07/09/etsy-new-seller-policy-2024-generative-ai)
- **[Fait, sources tierces]** Frais Etsy pour un vendeur français : 6,5 % de commission sur la transaction (livraison comprise), environ 0,17 € par annonce, environ 4 % + 0,30 € de frais de paiement, et une TVA de 20 % sur les frais Etsy. Les frais réglementaires pour la France passent de 0,47 % à 1,14 % à partir du 22 juin 2026 (non confirmé sur la page Etsy). — [Alura, juin 2026](https://www.alura.io/news/regulatory-operating-fee-june-2026), [eDesk FR](https://www.edesk.com/fr/blog/comment-fonctionnent-les-frais-de-vente-sur-etsy/), [Gelato FR](https://www.gelato.com/fr/blog/etsy-fees)
- **[Fait, sources tierces]** Gumroad : 10 % + 0,50 $ par vente directe, 30 % pour les ventes via Discover. Le coût total après frais de carte serait d'environ 13 à 19 %. **Contradiction** : Sellfy, Checkout Page et Swell indiquent que Gumroad est Merchant of Record depuis le 1er janvier 2025 et gère la TVA. Creem et Fungies, deux concurrents, affirment le contraire. La page d'aide de Gumroad n'a pas pu être lue. — [Sellfy, tarifs Gumroad](https://sellfy.com/fr/blog/tarifs-gumroad/), [Checkout Page](https://checkoutpage.com/blog/gumroad-fees), [Creem (concurrent)](https://www.creem.io/blog/gumroad-fees-2026-why-ai-tool-builders-are-moving-on)
- **[Fait]** Ko-fi prend 0 % sur les dons ponctuels et 5 % sur les ventes en boutique, les commissions (commandes personnalisées) et les abonnements. La formule Gold (12 $ par mois) supprime ces frais. Les frais PayPal ou Stripe s'ajoutent. Ko-fi propose un module « Commissions » prévu pour les commandes personnalisées. — [Aide Ko-fi, frais](https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee), [Ko-fi Commissions](https://help.ko-fi.com/hc/en-us/articles/360016170433)
- **[Fait]** Fiverr prélève 20 % au vendeur, pourboires compris. L'acheteur paie environ 5 à 5,5 % de frais de service (les sources divergent). — [Fiverr blog, commission](https://blog.fiverr.com/post/so-how-does-fiverr-commission-work-anyway), [Wise, paiements Fiverr](https://wise.com/gb/blog/fiverr-payments)

### Inferences
- **Calcul** sur une vente à 9,99 € (à partir des frais cités) : Stripe en direct ≈ 0,40 € ; Ko-fi ≈ 0,50 € + frais de paiement (≈ 0,90 €) ; Gumroad ≈ 1,45 € ou plus ; Etsy ≈ 1,6 à 1,8 € (commission + paiement + annonce + frais réglementaires, hors TVA sur les frais) ; Fiverr ≈ 2,00 €.
- **[Opinion]** Etsy était a priori le meilleur canal de découverte (recherche « custom … from your photo » déjà active). La règle d'octobre 2026 rend un pas-à-pas généré par IA vulnérable au retrait. On pourrait le présenter comme « art numérique personnalisé » plutôt que comme « guide », mais ce serait jouer sur la qualification, avec un risque de suspension du compte. À éviter comme canal principal.
- **[Opinion]** Fiverr permet un service « fait pour vous » à la demande, avec une visibilité intégrée. Les gigs « manga/anime » se vendent environ 50 $ ou plus, mais 20 % de frais et un prix à 9,99 € y sont peu cohérents. Ko-fi Commissions ou Gumroad conviennent comme caisse simple, mais apportent peu de trafic.
- **[Opinion, hors périmètre droit]** Les cases de manga sont des œuvres protégées. Les places de marché reçoivent des plaintes pour atteinte à la propriété intellectuelle, et une annonce qui affiche des cases d'ayants droit dans ses visuels s'expose davantage qu'un site propre. À recouper avec les notes « droit ».

### Gaps
- Le texte exact de la règle Etsy n'a pas été lu à la source (etsy.com/legal/creativity renvoie une erreur 403). Je n'ai trouvé aucune confirmation que les tutoriels de dessin sont explicitement visés.
- Je n'ai trouvé aucun exemple chiffré de vendeur de tutoriels de dessin manga sur Patreon ou Gumroad (prix, nombre de membres).
- Le statut de Merchant of Record de Gumroad en 2026 n'est pas tranché.

## Comparaison transversale et option au plus fort potentiel

### Takeaway
**[Opinion]** Sous les contraintes posées (8 semaines, 100 € maximum, pas d'avocat, coût de 1,35 à 9 $ par case), le meilleur potentiel revient à l'**option A en web app minimale** : dépôt, paiement Stripe ou Ko-fi, puis livraison semi-automatique avec contrôle humain avant envoi. Le trafic viendrait des communautés manga et dessin, en complément d'une place de marché tolérante (Ko-fi, voire Fiverr). Etsy est déconseillé à cause de l'interdiction des guides générés par IA. L'option B est déconseillée (peu d'abonnés payants, copie facile, perte de la fidélité). L'option C native est trop lente et trop coûteuse pour une première vente.

### Cited Findings
- Frais : Stripe 1,5 % + 0,25 € ([Stripe](https://www.stripe.com/fr/pricing/)) ; Ko-fi 5 % ([Ko-fi](https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee)) ; Gumroad 10 % + 0,50 $ ([Sellfy](https://sellfy.com/fr/blog/tarifs-gumroad/)) ; Etsy 6,5 % + paiement + annonce ([Gelato](https://www.gelato.com/fr/blog/etsy-fees)) ; Fiverr 20 % ([Fiverr](https://blog.fiverr.com/post/so-how-does-fiverr-commission-work-anyway)) ; Apple UE 15 % ([Apple](https://apple.com/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union)).
- Abonnés IA payants en France : 9 % de la population ([vie-publique](https://www.vie-publique.fr/en-bref/301989-barometre-du-numerique-2026-48-dutilisateurs-de-lia)).
- Interdiction par Etsy des guides générés par IA ([Value Added Resource](https://www.valueaddedresource.net/etsy-bans-ai-patterns/)).

### Inferences
Grille **[Opinion]** du chercheur :

| Critère | A. Service web (Stripe/Ko-fi) | B. Kit/Skill/GPT | C. App mobile à crédits | D. Place de marché |
| --- | --- | --- | --- | --- |
| Délai avant 1ʳᵉ vente | Court (2 à 4 semaines si le moteur est prêt) ; trafic à créer | Moyen ; canal de paiement officiel absent ou flou | Long (développement, revue en boutique) | Court sur Fiverr/Ko-fi ; Etsy risqué |
| Coût initial | ≈ 0 à 20 € (domaine, hébergement) | ≈ 0 € | Compte développeur + temps | ≈ 0 à 1 € (annonces) |
| Coût marginal | API 1,35 à 9 $ + ≈ 0,40 € de frais | ≈ 0 € (l'acheteur paie l'IA) | API + 15 % | API + 5 à 20 % |
| Passage à l'échelle | Bon (automatisable) | Très bon mais copiable | Bon | Limité par les règles de la plateforme |
| Contrôle qualité | Total (revue avant envoi possible) | Nul | Total | Total, mais la plateforme peut retirer l'annonce |
| Risque principal | Visibilité | Piratage, cible minuscule | Délai, budget | Etsy : retrait pour « guide généré par IA » |

- **[Opinion]** Le prix devrait être modulé selon la complexité (par exemple 9,99 € pour une case simple et 14,99 à 19,99 € pour une case chargée), sinon les cases chargées vendues 9,99 € sont à marge nulle ou négative, quel que soit le canal.

### Gaps
- Il n'existe pas de données de conversion pour ce type de produit. Seule une vente test (fausse porte ou précommande) le mesurera.
- La TVA (vente à distance UE et règle des 10 000 €) et le régime micro-entrepreneur sont hors périmètre de ces notes.
