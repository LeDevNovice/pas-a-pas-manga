# Spécification de design — la fausse porte

> Adoptée par Grégory le 2026-12-02 (ligne M1.14, décision Q8), à partir du brouillon de M1.13
> (`docs/plan/proposals/2026-12-02/docs/specs/design.md`).
> **Portée** : le texte exact de la page, ses états et, depuis le 2026-12-02 (ligne M2.1), son
> identité visuelle (§5), qui remplace la décision D11 (feuille de style minimale). Source de §5 : brief
> Impeccable `docs/plan/proposals/2026-12-02/teaser/brief.md`, adopté par Grégory le 2026-12-02.
>
> Conventions :
> - Entre « », le texte exact affiché, au caractère près.
> - Chaque texte porte sa source : `(source : …)`. « proposition » = rédigé par l'agent à partir de la
>   source citée, adopté par Grégory le 2026-12-02.
> - `[À TRANCHER Dn]` = un manque, renvoyé à une question du §4. Ce texte n'est pas encore écrit.
> - La page ne nomme aucune série, ni dans le texte visible ni dans ce document (REQ-33, décision Q10).

## 1. La page, dans l'ordre d'affichage

Une seule page, en français seulement, de langue déclarée `lang="fr"`, sans lien ni bouton vers une
autre langue (REQ-38, CA-38). Elle ne dépose aucun cookie (REQ-36) et ne demande aucune donnée de
paiement (REQ-22). Le texte ne dit ni « je » ni « nous » (décision D9 du 2026-12-02).

### 1.1 Titre

- Titre de la page (onglet et titre principal) : « Pas-à-pas manga »
  (source : nom du projet, `AGENTS.md` ; décision D1 du 2026-12-02).

### 1.2 Promesse

(REQ-20 ; CONTEXT.md « Promesse : le texte qui dit ce que fait le service » ; les trois phrases :
décision D2 du 2026-12-02)

- « Choisissez une case de manga. Recevez son pas-à-pas pour la redessiner au crayon, de la
  construction aux aplats. »
  (source : `AGENTS.md`, phrase de présentation ; docs/cadrage/03-pitch.md, « L'envie » : « on y dépose sa
  case de manga et on reçoit un pas-à-pas fidèle et détaillé » ; proposition)
- « Des repères et des contrôles placent les proportions avant le contour : l'erreur se voit tout de
  suite, pas au milieu du dessin. »
  (source : docs/cadrage/03-pitch.md §1, « une erreur de proportion ou de placement […] ne se voit qu'en
  cours de route » et « un échafaudage avant le contour, des repères, des rapports simples et des
  vérifications y répondent » ; proposition)
- « Rien n'est inventé : chaque étape reprend les traits de votre case, et à la fin toute l'encre est
  dessinée. »
  (source : docs/cadrage/03-pitch.md §3 « Le principe » : « le dessin n'est jamais inventé […] les étapes
  couvrent 100 % de l'encre » ; proposition)

### 1.3 Exemple noté

(REQ-20, CA-20 ; décision Q8 : un extrait du pas-à-pas de l'exemple et sa note)

- Intertitre : « Un exemple » (proposition).
- Présentation : « Quelques étapes d'un pas-à-pas fait sur une case de bande dessinée sous licence
  libre, d'un style proche du manga. »
  (source : docs/cadrage/02-recherche.md R10 §6 : « c'est un style influencé par le manga, pas un manga :
  l'exemple montre la méthode, pas la promesse exacte » ; le dire évite de laisser croire à une case de
  manga ; proposition)
- Extrait : quatre étapes du pas-à-pas de l'exemple, dans cet ordre, chacune avec sa légende telle que
  le pas-à-pas l'écrit (source : décision Q8 ; choix : décision D5 du 2026-12-02) :

  | Fichier | Légende | Texte alternatif (T1, 2026-12-02) |
  |---|---|---|
  | `site/exemple/etape-03.jpg` | « 03 Les repères clés » | « Étape 03 : à gauche, la case d'origine et ses repères clés en rouge ; à droite, les mêmes repères seuls sur la feuille. » |
  | `site/exemple/etape-05.jpg` | « 05 La tête en volume » | « Étape 05 : la tête construite en volume, sur la case et sur la feuille. » |
  | `site/exemple/etape-06.jpg` | « 06 Le corps en volume » | « Étape 06 : le corps construit en volume, sur la case et sur la feuille. » |
  | `site/exemple/etape-08.jpg` | « 08 Les yeux fermés et les sourcils » | « Étape 08 : les yeux fermés et les sourcils posés, avec un zoom sur une grille de 1 cm. » |

  Ce sont les images du moteur figé, telles quelles (`~/analyses/exemple/etapes/`, analyse du
  2026-12-02). Pas d'écran du rendu final : le modèle est un crayonné, dont les traits pâles ne
  comptent pas comme encre (docs/cadrage/notes/exemple.md).
- Note : « Note : réussie. Construction juste à 8 étapes sur 8, contrôles justes à 4 sur 4, parties
  tirées au sort justes à 3 sur 3. » — le résultat de la grille pour cette analyse (source : CONTEXT.md
  « Note » ; docs/cadrage/04-grille.md §5 ; docs/cadrage/notes/exemple.md ; décision D4 du 2026-12-02).
  La phrase reste affichée telle quelle ; elle est doublée de trois cases cochées : « Construction 8/8 »,
  « Contrôles 4/4 », « Parties tirées au sort 3/3 » (T3, 2026-12-02).
- Crédit, juste sous l'extrait (REQ-32, CA-32) :
  - « Dessin d'origine : David Revoy, sous licence CC BY 4.0. » — « CC BY 4.0 » est un lien vers
    `https://creativecommons.org/licenses/by/4.0/deed.fr`.
  - « Voir l'œuvre d'origine. » — lien vers l'œuvre d'origine,
    `https://www.peppercarrot.com/fr/viewer/sketchbook__2023-07-24_Pepper-feels-sorry_by-David-Revoy.html`
    (décision D6 du 2026-12-02 : l'adresse cachée derrière le lien convient, CA-33 ne vise que le texte
    visible).
  - « Case réduite à ses traits en noir et blanc et découpée en étapes. »
    (source : la licence CC BY 4.0 demande d'indiquer si l'œuvre a été modifiée,
    https://creativecommons.org/licenses/by/4.0/deed.fr ; docs/cadrage/03-pitch.md §3, calque de traits)
  - « David Revoy n'est pas associé à ce projet. »
    (source : REQ-32 ; docs/cadrage/03-pitch.md §3, « sans laisser entendre qu'il soutient le projet »)
  - Le texte visible des liens ne contient ni nom de série ni adresse (REQ-33).

### 1.4 Prix et bouton

(REQ-20, CA-20)

- Prix : « 9,99 € la case » (source : REQ-20 ; « la case » : docs/cadrage/03-pitch.md §3 P2, coût
  médian par case comparé à « un service hébergé à 9,99 € » ; décision D3 du 2026-12-02).
- Bouton : « Commander » (source : REQ-20, texte exact).

### 1.5 Aveu

(REQ-21, CA-21)

- Affiché au clic sur « Commander », avant le formulaire :
  « Ce n'est pas encore ouvert, et rien ne vous sera demandé. »
  (source : REQ-21, texte exact).
- Juste après : « Si l'offre vous intéresse, laissez quelques précisions : elles décideront si le
  service ouvre, et un e-mail vous préviendra s'il ouvre. »
  (source : docs/cadrage/02-recherche.md R10 §4, « offrir une vraie suite […] plutôt qu'une impasse » ;
  « s'il ouvre » : docs/cadrage/03-pitch.md, l'appétit 2 n'est décidé qu'au bilan ; proposition)

### 1.6 Formulaire

(REQ-23, CA-23 ; noms de champs : `docs/specs/technical.md` §4.3)

| Ordre | Libellé exact | Champ | Saisie | Obligatoire | Aide sous le libellé (proposition) |
|---|---|---|---|---|---|
| 1 | « E-mail » | `email` | adresse e-mail | oui (REQ-26) | — |
| 2 | « Case voulue » | `case_voulue` | texte libre | oui (REQ-26) | « La case que vous voudriez dessiner : la série, la scène. » (source : CONTEXT.md « Case voulue ») |
| 3 | « Prix accepté » | `prix_accepte` | nombre libre, suivi de « € », sans liste de choix ni valeur préremplie ; « 7,50 » et « 7.50 » valent 7,50 € ; 0 accepté, négatif refusé | oui (REQ-26, REQ-39) | « Le prix que vous accepteriez de payer pour une case, en euros. » |
| 4 | « Abonnement payant à une IA » | `abonnement_ia` | un choix parmi « Claude », « ChatGPT », « Aucun », aucun coché d'avance | oui (REQ-26) | — |
| 5 | « D'où venez-vous ? » | `provenance` | texte libre | non (décision D8 du 2026-12-02 : ce n'est pas une précision, CONTEXT.md) | « Le groupe, le forum ou le site qui vous a mené ici. » |
| 6 | « J'accepte un échange de 20 minutes pour parler de mes dessins. » | `echange_20_min` | case à cocher, décochée d'avance | non (REQ-24) | — |
| 7 | consentement (§1.7) | `consentement` | case à cocher, décochée d'avance | oui (REQ-25) | — |

- Champ caché `canal` : la valeur de `ref` du lien de suivi, sinon `direct` (REQ-27, REQ-37). Rien d'affiché.
- Pas de valeur préremplie dans « Prix accepté » : un exemple chiffré orienterait la réponse
  (proposition).
- 0 € est une réponse valable : le visiteur ne paierait pas (décision D13 du 2026-12-02).
- Les champs facultatifs (lignes 5 et 6) portent à côté de leur libellé, sans le changer, la mention
  « facultatif » (T2, 2026-12-02).
- Bouton d'envoi : « Envoyer mes précisions » (source : CONTEXT.md « Précisions » ; proposition).
- Les trois choix de l'abonnement reprennent CA-23 (« Claude, ChatGPT, aucun »), avec une majuscule
  à « Aucun » comme premier mot de son choix.

### 1.7 Consentement

(REQ-25 ; docs/cadrage/03-pitch.md §3 « RGPD », « un consentement explicite »)

- « J'accepte que mes réponses soient conservées et utilisées comme l'indique la mention ci-dessous. »
  (proposition)

### 1.8 Mention RGPD

(REQ-29, REQ-30, REQ-31 ; CA-29 à CA-31), placée juste sous le consentement, avant le bouton d'envoi :

- « Vos réponses sont stockées par Forminit, sur des serveurs situés en Irlande (Union européenne). »
  (source : REQ-29 ; ADR-0007 ; relevé de M1.1 du 2026-12-01 : « All submission data is stored on AWS
  servers in Ireland (EU) », https://forminit.com/ et https://forminit.com/security/)
- « Elles servent seulement à vous prévenir de l'ouverture du service et à vous proposer un échange. »
  (source : REQ-30, texte de la règle)
- « Les e-mails seront supprimés au plus tard le 30 juin 2027. » (source : REQ-31 ; décision Q12)
- « Responsable des réponses : Grégory Saison. Pour consulter ou supprimer vos réponses, écrivez à
  gregory.saison@proton.me. »
  (source : décision D7 du 2026-12-02 ; le RGPD demande d'informer sur l'identité du responsable et sur
  les droits de la personne)
- « La mesure d'audience, GoatCounter, hébergée en Finlande et en Allemagne, ne dépose aucun cookie. »
  (source : REQ-36 ; ADR-0006 ; hébergement : relevé de M1.1, https://www.goatcounter.com/help/privacy ;
  décision D10 du 2026-12-02)

### 1.9 Messages

Le script affiche ces messages à la place des bulles du navigateur, qui ne nomment pas le champ
manquant ; les attributs `required` et `type="email"` restent dans le HTML (ADR-0005)
(décision D12 du 2026-12-02 ; CA-26).

| Quand | Où | Texte exact | Source |
|---|---|---|---|
| Envoi avec une ou plusieurs précisions vides | au-dessus du bouton d'envoi ; rien n'est envoyé | « Il manque : `<libellés manquants, dans l'ordre du formulaire, séparés par des virgules>`. » Exemple : « Il manque : Prix accepté. » | REQ-26, CA-26 (le message nomme le champ) ; décision D12 |
| E-mail mal formé | idem | « E-mail : cette adresse n'est pas valide. » | ADR-0005, validation `type="email"` ; proposition |
| « Prix accepté » qui n'est pas un nombre positif ou nul | idem | « Prix accepté : indiquez un nombre positif ou nul, en euros. » | REQ-39 ; décision D13 |
| Consentement non coché (précisions complètes) | idem ; rien n'est envoyé | « Cochez la case de consentement pour envoyer vos précisions. » | REQ-25, CA-25 ; proposition |
| Envoi accepté par le service de formulaire | à la place du formulaire | « Merci, votre inscription est enregistrée. Un e-mail vous préviendra si le service ouvre. » | REQ-34, CA-34 ; proposition |
| Idem, échange coché | à la suite du message précédent | « Vous avez accepté un échange de 20 minutes : un e-mail vous proposera un moment. » | REQ-24, REQ-30 ; proposition |
| Refus du service, erreur réseau ou aucune réponse en 10 s | au-dessus du bouton d'envoi ; le formulaire reste rempli | « L'inscription a échoué. Vos réponses sont toujours là : réessayez dans quelques secondes. » | REQ-35, CA-35 ; « quelques secondes » : Forminit refuse plus d'un envoi toutes les 5 s par adresse IP (relevé de M1.1) ; proposition |

Quand plusieurs problèmes se cumulent, un seul message s'affiche, le premier de ce tableau qui
s'applique (proposition).

## 2. États

| État | Ce que voit le visiteur | Comment il y entre | Comment il en sort |
|---|---|---|---|
| **Chargée** | Titre, promesse, exemple noté avec son crédit, prix, bouton « Commander ». Ni aveu ni formulaire. | Ouverture de la page ; la visite part vers la mesure d'audience avec l'adresse de la page, `ref` compris (REQ-28). | Clic sur « Commander ». |
| **Formulaire affiché** | Tout l'état « Chargée », puis, sous le bouton, l'aveu, la phrase qui le suit et le formulaire (§1.5 à §1.8). Le bouton « Commander » reste visible ; un nouveau clic ne change rien. | Clic sur « Commander » (REQ-21, CA-21). Retour depuis « Échoué ». Envoi refusé par la page (§1.9) : on reste dans cet état, avec le message. | Envoi valide → « Envoi en cours ». |
| **Envoi en cours** | Le formulaire, champs et bouton d'envoi inactifs ; le bouton d'envoi affiche « Envoi en cours… ». | Envoi valide : précisions complètes, prix valable et consentement coché. | Réponse acceptée → « Confirmé » ; refus, erreur ou 10 s sans réponse → « Échoué » (REQ-35). |
| **Confirmé** | Le message de confirmation à la place du formulaire (§1.9). L'aveu reste au-dessus. | Le service de formulaire accepte l'inscription (REQ-34, CA-34). | Aucune sortie : recharger la page revient à « Chargée ». |
| **Échoué** | Le formulaire, toujours rempli et de nouveau actif, et le message d'échec (§1.9). | Refus, erreur réseau ou aucune réponse en 10 s (REQ-35, CA-35). | Nouvel envoi → « Envoi en cours ». |

(source des états : ligne M1.13 du plan ; product.md §3.3 ; sorties et contenus : proposition)

## 3. Règles couvertes par ce texte

| Règle | Où |
|---|---|
| REQ-20 | §1.2, §1.3, §1.4 |
| REQ-21 | §1.5, état « Formulaire affiché » |
| REQ-22 | §1, §1.6 (aucun champ de paiement) |
| REQ-23, REQ-39 | §1.6 |
| REQ-24 | §1.6 ligne 6, §1.9 |
| REQ-25, REQ-26 | §1.6, §1.7, §1.9 |
| REQ-27, REQ-37 | §1.6, champ caché `canal` |
| REQ-28 | état « Chargée » |
| REQ-29 à REQ-31 | §1.8 |
| REQ-32 | §1.3, crédit |
| REQ-33 | conventions, §1.3 |
| REQ-34, REQ-35 | §1.9, §2 |
| REQ-36 | §1, §1.8 |
| REQ-38 | §1 |

## 4. Questions encore ouvertes

Tranchées le 2026-12-02 : D1 à D13 (voir les sections citées ; D4, D5 et D6 au §1.3, avec l'exemple
noté de B2'). T1 à T4 du brief teaser tranchées le 2026-12-02 : T1 (§1.3), T2 (§1.6), T3 (§1.3),
T4 : aucun intertitre pour l'offre.

## 5. Identité visuelle

(source : brief Impeccable du 2026-12-02, §3 à §5 ; critique et audit Impeccable du 2026-12-02 ;
choix de Grégory du 2026-12-02 : ton « feuille de construction » mêlé à la planche de manga, mouvement
ambitieux, direction « papier manuscrit du mangaka » mise en planche)

### 5.1 Monde

- La page est une feuille de manuscrit manga avant encrage : fond papier blanc épais (pas crème),
  guides au crayon bleu non reproductible, cadre intérieur, marques de coupe aux coins, encre noire,
  et le rouge des repères de l'exemple comme seul accent.
- Composition en **planche** : des cases de tailles différentes séparées par des gouttières, une grande
  case pour l'accroche, une case qui déborde du cadre intérieur ; pas une colonne unique.
- Trame de construction : grille de 1 cm et tiers ; repères lettrés rouges (A, B, C…) comme marqueurs de
  section ; numéros d'étape comme numérotation.
- Formes ajoutées uniquement non figuratives (REQ-33) : guides, grille, cadre, tiers, marques de coupe,
  gouttières, repères lettrés, coches. Aucun autre dessin que les quatre étapes de l'exemple.

### 5.2 Couleur et typographie

- Couleur, stratégie restreinte : blanc papier, encre noire, bleu non reproductible pour toute la
  structure, rouge des repères pour l'action principale et l'aveu. Contrastes WCAG AA au moins.
- Typographie : une face d'affiche au caractère de lettrage de titre de chapitre pour l'accroche, une
  face de texte très lisible pour le corps et le formulaire, des chiffres tabulaires pour les mesures.
  Faces sous licence libre, fichiers `woff2` dans `site/`, deux au plus ; aucune police chez un tiers.

### 5.3 Parcours visuel

1. Premier écran : le nom en petit, comme un titre de série dans la marge ; la première phrase de la
   promesse en accroche dans la grande case ; l'étape 03 dans une case voisine ; le cartouche « 9,99 € la
   case — Commander » visible au premier écran sur ordinateur, juste sous le pli sur téléphone.
2. L'exemple en planche de quatre cases (03, 05, 06, 08), puis la note (phrase et trois cases cochées),
   puis le crédit, plus discret. Chaque image mène à sa version pleine taille.
3. L'offre : prix et bouton réunis dans un cartouche ; « Commander » est l'action principale de la page.
4. Au clic : la page amène l'aveu à l'écran et lui donne le focus ; l'aveu est une case à part, de plus
   grand poids visuel que le prix.
5. Le formulaire reste sobre et lisible, sans effet ; champs obligatoires d'abord ; mention RGPD en bloc
   compact entre le consentement et le bouton d'envoi.
6. La confirmation remplace le formulaire dans une case, annoncée aux lecteurs d'écran.

### 5.4 Mouvement

- Une seule idée : **crayonné bleu, puis encrage**. Les guides et le cadre se tracent, puis images et
  texte apparaissent à l'encre.
- À l'arrivée (premier écran, en moins d'une seconde et demie), au défilement (cases de l'exemple) et à
  l'ouverture de l'aveu. Jamais sur le formulaire.
- Seulement `transform`, `opacity`, `clip-path` et traits SVG ; aucune bibliothèque (ADR-0005).
- Avec `prefers-reduced-motion`, tout est dessiné et encré d'emblée.
- Le mouvement ne retarde jamais la lecture de l'aveu ni l'accès au bouton.

