# 01 — Le problème

Légende : `[dit]` = Grégory l'a dit (avec la date) · `[source]` = lien ou document · `[hypothèse]` = à vérifier.

## Décisions de cadrage `[dit 2026-11-28]`

- **Cible de la V1** : un produit public.
- **Appétit** : plus de 2 mois.
- **But de l'appli** : réussir chaque modèle choisi, pas apprendre à dessiner sans modèle. → guidage maximal, sans retrait progressif (dit le 2026-11-28 ; voir `test-goku/README.md`).
- **Conséquence sur le dimensionnement** : un produit public ne se cadre pas sur les seuls dires de son porteur. Il faut de vrais entretiens avec d'autres dessinateurs (questions plus bas), donc compter plusieurs jours de cadrage plutôt qu'une session.

## Énoncé du problème (validé par Grégory le 2026-11-28)

**Qui** : des amateurs qui aiment reproduire des dessins de manga qu'ils choisissent eux-mêmes, sans connaître les méthodes de construction.
**Le problème** : ils recopient directement les traits définitifs. Une erreur de proportion ou de placement (surtout sur le visage) ne se voit qu'en cours de route, et le dessin finit abandonné. Ils renoncent aussi aux modèles qui leur plaisent mais qui ont l'air trop difficiles. Les tutos pas-à-pas aident, mais ils n'existent que pour les dessins choisis par leurs auteurs.
**Preuves** : un seul cas, celui de Grégory `[dit 2026-11-28]`. Que d'autres vivent la même chose reste une `[hypothèse]` (H1).

**Ce qu'ils font à la place**
- Recopier une référence affichée en plein écran, à l'instinct `[dit 2026-11-28]`.
- Suivre des tutos existants, mais seulement sur les dessins qui y sont proposés `[dit 2026-11-28]`.
- Ce que font les autres (calque, grille, livres, cours…) : inconnu, à découvrir en entretien.

**Ce qui changerait pour eux** : terminer les dessins qu'ils abandonnent aujourd'hui, et oser des modèles plus difficiles `[dit 2026-11-28]`.

## Parcours principal, vu de l'utilisateur (à gros traits, erreurs comprises)

1. **Il choisit un dessin qui lui plaît** : capture d'écran, photo d'une page papier, image trouvée sur le web.
   - Erreurs possibles : photo de travers ou floue ; case chargée (plusieurs personnages, texte, décor, trames) ; image très petite.
2. **Il donne l'image et dit ce qu'il veut dessiner** (tout, ou un seul personnage).
   - Erreur possible : il ne sait pas quoi garder ou laisser de côté (onomatopées, décor, lignes de vitesse).
3. **Il reçoit un pas-à-pas** : de la construction jusqu'au trait, aux détails, puis aux noirs et aux trames.
   - Erreurs possibles : une construction qui ne colle pas à l'image ; des sauts trop grands entre deux étapes ; une étape fausse ou incohérente avec la précédente.
4. **Il dessine sur papier, étape par étape**, en comparant sa feuille au pas-à-pas.
   - Erreur possible : il dévie à une étape sans s'en rendre compte, et l'écart se propage.
5. **Il termine et compare son dessin à l'original.**
   - Erreur possible : il rate quand même, sans savoir si la faute vient de lui ou du pas-à-pas.

## Registre des hypothèses

Types : D = désirabilité · U = utilisabilité · F = faisabilité · V = viabilité · É = éthique/légal. Impact (I) et incertitude (U) notés de 1 à 3 ; le tableau est trié par risque (I × U).

| # | Hypothèse | Type | Preuve actuelle | Comment la tester | I×U |
|---|---|---|---|---|---|
| H3 | À partir d'une image *finie*, on peut produire automatiquement une construction (formes de base, axes, repères de proportions) qui colle vraiment à l'image. | F | Aucune | Recherche sur l'état de l'art (génération de croquis et d'ordre de tracé, estimation de pose sur du manga), puis essai manuel sur les 3 exemples. | 3×3 |
| H4 | On peut produire des étapes intermédiaires (images successives ou vidéo) fidèles à l'image source, sans inventer de traits. | F | Aucune | Recherche (outils et modèles existants), puis essai sur les 3 exemples. | 3×3 |
| H1 | D'autres amateurs ratent leurs reproductions de manga à la construction (proportions, placement). | D | Grégory seul | Entretiens avec 5 dessinateurs amateurs. | 3×3 |
| H2 | Ces amateurs veulent un pas-à-pas pour *leur* image plutôt que les tutos existants. | D | Grégory seul | Entretiens, et observer s'il y a des demandes de « comment dessiner X » sur les forums et réseaux. | 3×3 |
| H9 | Analyser des images de manga protégées et en redistribuer des étapes dérivées est acceptable : droit d'auteur, conditions des API d'IA, règles des stores. | É | Aucune | Recherche ciblée. | 3×3 |
| H8 | Le coût de génération d'un pas-à-pas par image est compatible avec un prix que les utilisateurs accepteraient (ou avec un modèle gratuit soutenable). | V | Aucune | Recherche (coûts des API, prix des concurrents) et question sur les dépenses passées en entretien. | 3×3 |
| H10 | Aucune appli existante ne fait déjà ça assez bien. | D | Aucune | Recherche sur les concurrents. | 3×2 |
| H5 | Avec un pas-à-pas qui commence par la construction, Grégory termine un dessin qu'il aurait raté sinon. | U | Il trouve les tutos « généralement bien plus faciles » `[dit 2026-11-28]` | Test sans appli : faire un pas-à-pas à la main ou avec une IA, le corriger, puis il dessine en le suivant. | 3×2 |
| H7 | Il existe une manière reconnue d'enseigner la reproduction pas à pas d'un dessin manga, sur le fond comme sur la forme. | U | Aucune ; il existe sans doute plusieurs écoles | Recherche sur la pédagogie du dessin. | 2×2 |
| H6 | L'utilisateur sait vérifier, à chaque étape, que sa feuille correspond au pas-à-pas. | U | Aucune | Même test que H5 : observer où il décroche. | 2×2 |
| H11 | Grégory peut construire cette V1 seul dans l'appétit fixé (développeur back-end, connaît React). | F | Son profil | Dépend de H3 et H4 ; à réévaluer après la recherche. | 2×2 |
| H12 | Une couche de justesse 2D *calculée* depuis l'image (enveloppe, axes, repères, rapports simples) suffit à corriger les proportions dans une copie, sans inventer de construction. *(ajoutée après la recherche 2)* | F/U | Principes convergents des écoles (voir 02-recherche, §4) | Pas-à-pas fait à la main sur une case, puis prototype de calcul des repères | 3×3 |
| H13 | Les points de contrôle (vérifier distances et alignements) comptent autant que les étapes de dessin. *(ajoutée après la recherche 2)* | U | Psychologie du dessin, ArtKrit, Sketchwise | Même test que H5 | 2×2 |

| H14 | Si l'image ne quitte pas le téléphone (ou n'est traitée que de façon transitoire) et que seules des données géométriques sortent, l'usage reste dans la copie privée de l'utilisateur. *(ajoutée après la recherche 3)* | É/V | VCAST, 自炊代行, Infopaq (voir 02-recherche, §3) | Consultation d'un avocat en propriété intellectuelle | 3×3 |
| H15 | Il existe un fournisseur d'IA de vision compatible avec un public mineur et sans conservation des images, ou bien un modèle sur le téléphone suffit. *(ajoutée après la recherche 3)* | F/É | Gemini API exclu en l'état | Lecture des conditions d'Anthropic, d'OpenAI et autres ; essai d'un modèle local | 3×2 |

| H16 | Un LLM qui reçoit seulement la géométrie (points clés, axes, contours simplifiés), sans voir l'image, propose une construction 3D et des explications assez bonnes. *(ajoutée après la recherche 4)* | F | Aucune | Comparer sur les 3 cases : un LLM avec l'image, un LLM sans l'image | 3×3 |

| H17 | L'utilisateur accepte de poser lui-même ~10 repères (30 à 60 s) sur sa case, et les place assez justement pour que les contrôles soient utiles. *(ajoutée après la recherche 5)* | U/F | Les détecteurs du commerce échouent ; une IA en ligne qui mesure en boucle réussit, mais coûte et pose un risque juridique | Prototype « toucher 10 points » ; précision des points posés par Grégory sur les 3 cases | 3×2 |

Statut mis à jour des hypothèses après la recherche : voir `02-recherche.md`, sections « Mise à jour du registre ».

## Questions à poser à d'autres dessinateurs (H1, H2, H8)

À poser à 5 amateurs qui reproduisent des dessins de manga. Pistes pour les trouver : son audience @LeDevNovice, des communautés de dessin (Reddit, Discord), son entourage. Laisser parler, ne pas présenter l'idée avant la fin.

1. Raconte-moi le dernier dessin que tu as essayé de reproduire : comment tu t'y es pris, du premier trait à la fin ?
2. La dernière fois qu'un dessin ne s'est pas passé comme tu voulais : qu'est-ce qui a coincé, à quel moment, et qu'est-ce que tu as fait ensuite ?
3. Comment as-tu choisi ce modèle ? Y a-t-il un dessin que tu voulais faire et que tu n'as pas tenté ? Pourquoi ?
4. Qu'as-tu déjà utilisé pour t'aider (tutos, livres, applis, calque, grille, cours…) ? Qu'est-ce que ça t'a apporté, et pourquoi as-tu arrêté ?
5. La dernière fois que tu as dépensé de l'argent pour progresser en dessin, c'était pour quoi, et combien ?

## Notes d'entretien

### Comment il fait aujourd'hui `[dit 2026-11-28]`

> À chaque fois moi je cherche effectivement l'image de référence sur internet, puis je la mets en plein écran
> sur mon ordinateur ou sur mon téléphone, et ensuite je fais l'implémentation en réfléchissant et en
> choisissant à l'instinct, selon moi, ce qui m'apparaît comme la manière la plus naturelle de l'implémenter.

Ce que fait aujourd'hui Grégory :
1. Il cherche l'image de référence sur internet.
2. Il l'affiche en plein écran sur son ordinateur ou son téléphone.
3. Il dessine en choisissant l'ordre et la méthode à l'instinct.

### Ce qui coince `[dit 2026-11-28]`

> Justement c'est pas toujours que ça marche bien. Parfois je me rate sur un dessin, et peut-être que
> justement, si j'avais eu l'étape par étape de son implémentation basée sur des recherches complètes et
> détaillées et des réflexions approfondies concernant les meilleures manières de faire, j'aurais réussi. Ou
> même j'aurais pu choisir un modèle qui me plaît même si je sais qu'il est plus difficile, et que j'aurais pas
> osé tenter sans un étape par étape le plus détaillé et qualitatif possible justement.

Deux problèmes possibles, dits de façon générale (« parfois ») et pas encore rattachés à un cas réel :
- **P1. Des dessins ratés.** Parfois le dessin rate. On ne sait pas encore à quelle étape (proportions, mise en place, détails, noirs…) ni ce qu'il en fait ensuite (il abandonne, il recommence, il le garde).
- **P2. Des modèles évités.** Il ne tente pas certains modèles qui lui plaisent parce qu'il les juge trop difficiles.

`[hypothèse]` Le pas-à-pas aurait fait réussir le dessin raté (P1) et l'aurait fait oser le modèle difficile (P2). C'est son explication à lui, pas encore un fait : la cause de l'échec n'est pas établie.

### P1 — le dernier dessin raté `[dit 2026-11-28]`

> Je l'ai abandonné, et c'était parce que je me suis rendu compte d'un problème de proportion au bout d'un
> moment, et aussi de positionnement des éléments, notamment du visage, et de la manière de le dessiner de la
> bonne manière.

- **Issue** : dessin abandonné.
- **Ce qui a raté** : les proportions, et le placement des éléments, surtout ceux du visage (et la façon de dessiner le visage).
- **Quand il s'en est aperçu** : « au bout d'un moment », donc en cours de route, pas dès les premiers traits.
- Pas encore dit : quel dessin c'était, et comment il a commencé (les premiers traits).

`[hypothèse]` Le dessin a raté à la mise en place (proportions, placement), pas au rendu (noirs, trames, finitions). Si c'est confirmé, la valeur du pas-à-pas se joue d'abord sur la construction.
`[hypothèse]` L'erreur s'est vue trop tard pour être corrigée sans tout reprendre, d'où l'abandon.

### Sa méthode de départ `[dit 2026-11-28]`

> Non, justement, j'ai pas ces connaissances qu'on peut retrouver des fois dans des tutos imagés ou en vidéo
> par exemple, où on les voit faire des premiers traits et formes quitte à les gommer après. Moi je fais
> vraiment les traits que je vois sur le dessin, j'essaie de les mettre correctement au bon endroit, c'est
> tout. Et je me dis que l'application ça pourrait être cette solution justement : donner l'image de
> référence et, de la meilleure des manières possibles, en retirer ce genre d'étape par étape tiré de la
> science du dessin et plus particulièrement du manga.

- **Ce qu'il fait** : il recopie directement les traits définitifs qu'il voit, en essayant de les placer au bon endroit. Pas de formes de base, pas de lignes de construction.
- **Ce qu'il connaît sans le pratiquer** : il a vu, dans des tutos imagés ou vidéo, des dessinateurs poser d'abord des formes et des traits de construction qu'ils gomment ensuite.
- **Ce qu'il attend de l'appli** : qu'elle produise, pour *son* image de référence, ce type de pas-à-pas construction → finition.

`[hypothèse]` Le dessin raté (P1) vient de l'absence de construction : sans repères posés au départ, une erreur de proportion ne se voit que tard. C'est cohérent avec ce qu'il a dit, mais pas encore vérifié.

### Pourquoi les tutos existants ne suffisent pas `[dit 2026-11-28]`

> J'y vois pas forcément de problème à ces solutions existantes en soi, mais le problème c'est que ce sont des
> dessins choisis par l'auteur de ces tutos, et donc on se cantonne à ce qui est dispo plutôt qu'à nos propres
> envies de dessin en soi.

- **La méthode des tutos ne le gêne pas.**
- **Ce qui le gêne, c'est le catalogue** : le tuto porte sur un dessin choisi par son auteur, pas sur la case ou l'illustration qui lui donne envie à lui.
- Pas encore dit : s'il a déjà suivi un tuto de bout en bout, en dessinant en même temps, et avec quel résultat.

`[hypothèse]` Avec un pas-à-pas de construction sur un dessin choisi par lui, il réussit là où il abandonne aujourd'hui. Ça suppose deux choses : qu'il suive un pas-à-pas jusqu'au bout (utilisabilité), et que la construction règle bien le problème de proportions (désirabilité et efficacité). On peut le tester à la main, sans appli, avec un pas-à-pas fait sur une de ses images.

### Son expérience des tutos `[dit 2026-11-28]`

> Tout dépend de la qualité du tuto en soi, et justement de la qualité de la forme et du fond de ce step by
> step du dessin. Mais je trouve que c'est généralement bien plus facile à suivre, et donc à implémenter
> soi-même, plutôt que de se lancer seul sans aucune direction.

- Il a donc déjà suivi des tutos, et il les trouve en général plus faciles que de dessiner seul, sans direction. Il n'a pas encore cité de cas précis.
- Pour lui, l'intérêt d'un tuto dépend de sa qualité, sur la forme (la présentation) comme sur le fond (la méthode).

`[hypothèse]` La qualité du pas-à-pas est un critère central : un pas-à-pas médiocre ne vaut pas mieux que pas de pas-à-pas du tout. Il reste à dire ce qui rend un tuto bon ou mauvais pour lui.

### Comment définir un « bon » pas-à-pas `[dit 2026-11-28]`

> Plutôt que de me baser sur mon expérience personnelle et mes préférences, j'aimerais faire des recherches
> complètes et détaillées et des réflexions approfondies sur l'état de l'art de ce domaine du dessin en
> général, et plus particulièrement du dessin manga, et de l'état de l'art de l'implémentation pas à pas d'un
> dessin et de cette philosophie, pour en ressortir, après vérification approfondie, ce qui apparaît comme la
> meilleure manière de le faire sur le fond et sur la forme, unanimement plébiscitée.

- Il choisit de faire reposer les critères de qualité sur une recherche (pédagogie du dessin, construction propre au manga, format des pas-à-pas), pas sur ses goûts. → question de recherche pour la phase 2.
- `[hypothèse]` Il existe un consensus clair sur la meilleure façon d'enseigner la reproduction d'un dessin. À vérifier : en pédagogie du dessin, il y a souvent plusieurs écoles (construction par volumes, mesure et visée, grille, contours…).
- Garde-fou : même si les critères viennent de la recherche, c'est lui qui juge au final si le pas-à-pas l'a fait réussir. Le test reste son dessin terminé.

## Questions ouvertes

- Validation de l'énoncé du problème par Grégory.
- P1 : quel dessin c'était (pour en faire un cas test).
- P2, un cas réel : un modèle qu'il n'a pas osé tenter, et ce qui lui faisait peur dedans.
