# Proposition — la fausse porte en teaser (brief Impeccable `shape`, 2026-12-02)

> Proposition de l'agent, à relire et adopter par Grégory. Rien ici n'est encore une spec.
> Sources : critique et audit Impeccable du 2026-12-02 (`.impeccable/critique/`, `.impeccable/audit/`),
> `PRODUCT.md`, `docs/specs/design.md`, choix de Grégory du 2026-12-02 (identité puis le reste ; ton
> « feuille de construction » mêlé à la planche de manga ; mouvement ambitieux ; direction « papier
> manuscrit du mangaka » avec la planche dynamique de la prépublication, argumentaire de l'agent validé).
> Le tirage Impeccable a tourné sans challengers (télémétrie coupée) : directions construites par l'agent.

## 1. Pour qui, pour quoi

- **Qui arrive** : un amateur francophone qui dessine des cases de manga, venu d'un lien dans une
  communauté de dessin, sur téléphone ou sur ordinateur à parts égales. Il n'a rien demandé.
- **Mode** : Persuade. En quelques secondes il doit comprendre l'offre, voir une preuve que seul ce
  produit peut montrer, et trouver l'action.
- **Action** : « Commander », puis l'aveu, puis les précisions (P4).

## 2. Résultat et preuve

- **Preuve** : les quatre étapes réelles du moteur figé sur l'exemple sous CC BY 4.0 (modèle et feuille
  côte à côte, repères rouges, grille de 1 cm) et leur note (8/8, 4/4, 3/3). Rien d'autre n'est montré
  comme résultat, rien n'est inventé.
- **Vérité propre au produit** : la construction avant le trait. La page la montre en se construisant
  elle-même.

## 3. Direction retenue : le papier manuscrit du mangaka, mis en planche

- **Monde** : la feuille de manuscrit manga avant encrage. Fond papier blanc épais (pas crème), guides au
  crayon bleu non reproductible, cadre intérieur, marques de coupe (tombo) aux coins, encre noire au
  G-pen, et le rouge des repères de l'exemple comme seul accent.
- **Ce que la prépublication apporte** (le « mêlé ») : la composition en **planche**. Pas une colonne :
  des cases de tailles différentes séparées par des gouttières, une grande case pour l'accroche, une case
  qui déborde du cadre intérieur, une lecture qui guide l'œil case après case.
- **Ce que la feuille de construction apporte** : la grille de 1 cm et les tiers comme trame de mise en
  page ; des repères lettrés rouges (A, B, C…) comme marqueurs de section ; les numéros d'étape comme
  numérotation (« 03 Les repères clés » existe déjà dans les légendes).
- **Couleurs** (stratégie « Restreinte, un accent qui travaille ») : blanc papier, encre noire, bleu
  non reproductible pour toute la structure (guides, grille, gouttières esquissées), rouge des repères
  pour l'action et l'aveu. Valeurs exactes fixées au code, contrastes AA vérifiés.
- **Typographie** (intention, faces choisies au code avec skill `decide`, licences libres, fichiers
  dans `site/`) : une face d'affiche au caractère de lettrage de titre de chapitre pour l'accroche ;
  une face de texte sobre et très lisible pour le corps et le formulaire ; des chiffres tabulaires pour
  les mesures (9,99 €, 8/8). Aucune police chargée chez un tiers.

## 4. Premier écran et parcours

1. **Premier écran** : le nom en petit, posé comme le titre de série dans la marge ; la première phrase
   de la promesse en accroche dans la grande case ; une case voisine montre déjà l'étape 03 avec ses
   repères ; le cartouche « 9,99 € la case — Commander » visible dès le premier écran sur ordinateur,
   juste sous le pli sur téléphone. À l'arrivée, les guides bleus se tracent puis les traits s'encrent
   (moins d'une seconde et demie).
2. **L'exemple** : une planche de quatre cases (03, 05, 06, 08) qui se construisent au défilement :
   chaque case apparaît d'abord en guides bleus, puis l'image s'encre. Sous la planche, la note en trois
   cases cochées (8/8 · 4/4 · 3/3), puis le crédit, plus discret.
3. **L'offre** : le cartouche prix et bouton, l'action principale de la page, impossible à manquer.
4. **Au clic sur « Commander »** : la page défile jusqu'à l'aveu, qui s'ouvre comme une case qui se
   dessine (cadre bleu tracé, puis texte encré), avec le focus dessus. L'aveu a plus de poids visuel
   que le prix : c'est le centre moral de la page.
5. **Le formulaire** : sobre, dans la feuille, sans effet ; champs obligatoires d'abord, facultatifs
   ensuite ; mention RGPD en bloc compact entre le consentement et le bouton.
6. **Fin** : la confirmation remplace le formulaire dans une case encrée, annoncée aux lecteurs d'écran.

## 5. Mouvement (ambitieux, mais au service de la promesse)

- Une seule idée de mouvement, répétée : **crayonné bleu, puis encrage**. Tracé des guides et du cadre
  (SVG `stroke-dashoffset` ou masques CSS), puis révélation des images et du texte à l'encre.
- Déclenché à l'arrivée (premier écran), au défilement (cases de l'exemple) et au clic (aveu).
- Uniquement `transform`, `opacity`, `clip-path` et traits SVG ; aucune bibliothèque ; aucun effet sur
  le formulaire.
- `prefers-reduced-motion` : tout est déjà dessiné et encré, sans animation, et l'état reste lisible.
- Le mouvement ne doit jamais retarder la lecture de l'aveu ni l'accès au bouton.

## 6. Limites

- **Ne change pas** : le texte exact de `design.md` (sauf propositions §8 adoptées), l'ordre des
  sections, le comportement du formulaire, les champs envoyés, la mesure d'audience, la mention RGPD,
  le crédit, l'honnêteté (aveu au clic, avant toute question).
- **Aucun dessin** autre que les quatre étapes de l'exemple. Les formes graphiques ajoutées sont non
  figuratives : guides, grille, cadre, tiers, marques de coupe, gouttières, repères lettrés, coches.
- **Ce qui rendrait le résultat faux, même joli** : une page qui cache l'aveu ou le rend décoratif ;
  des trames et des cases obliques partout (costume) ; un formulaire illisible ou animé ; une page lourde
  sur téléphone ; une requête vers un tiers non nommé dans la mention RGPD.

## 7. États

Ceux de `design.md` §2, inchangés : Chargée, Formulaire affiché, Envoi en cours, Confirmé, Échoué.
L'état « Envoi en cours » et le refus d'un prix non valable sont enfin codés (BLOCK du checkpoint J).

## 8. Propositions de texte (à adopter dans design.md, sinon non codées)

- **T1 — textes alternatifs des images** (critique F7) :
  - 03 : « Étape 03 : à gauche, la case d'origine et ses repères clés en rouge ; à droite, les mêmes repères seuls sur la feuille. »
  - 05 : « Étape 05 : la tête construite en volume, sur la case et sur la feuille. »
  - 06 : « Étape 06 : le corps construit en volume, sur la case et sur la feuille. »
  - 08 : « Étape 08 : les yeux fermés et les sourcils posés, avec un zoom sur une grille de 1 cm. »
- **T2 — « (facultatif) »** ajouté aux libellés « D'où venez-vous ? » et de l'échange de 20 minutes (F12).
- **T3 — note de l'exemple** (F9) : garder la phrase exacte, et l'afficher aussi en trois cases :
  « Construction 8/8 », « Contrôles 4/4 », « Parties tirées au sort 3/3 ». Ou la reformuler — à trancher.
- **T4 — intertitre de l'offre** : aucun aujourd'hui ; proposition « L'offre » ou rien. À trancher.

## 9. Constats de la critique couverts

F1 à F19 (`.impeccable/critique/2026-12-02T12-54-44Z__site-index-html.md`), répartis dans le jalon M2
proposé (`plan-M2.md`). F15 (« Sur ta feuille » dans les images) reste hors de la page : images figées.
