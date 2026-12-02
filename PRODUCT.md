# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Des amateurs francophones qui aiment redessiner au crayon des cases de manga qu'ils choisissent eux-mêmes,
sans connaître les méthodes de construction. Ils recopient directement les traits définitifs ; une erreur
de proportion ou de placement ne se voit qu'en cours de route, et le dessin finit abandonné
(docs/cadrage/03-pitch.md §1). Ils arrivent sur la fausse porte par un lien partagé dans une communauté de
dessin francophone (Discord, Reddit, forums), sur téléphone et sur ordinateur à parts égales
(Grégory, 2026-12-02). Ils n'ont rien demandé : la page doit les arrêter en quelques secondes.

## Product Purpose

« Pas-à-pas manga » transforme une case de manga choisie par l'utilisateur en pas-à-pas fidèle pour la
redessiner au crayon, de la construction aux aplats. Aujourd'hui le service n'existe pas : la surface
publique est une **fausse porte** honnête (appétit 1, preuve à coût nul) qui mesure la demande. Succès de la
page : un visiteur venu d'une communauté comprend la promesse, voit l'exemple, clique sur « Commander »,
lit l'aveu, et laisse ses précisions (e-mail, case voulue, prix accepté, abonnement à une IA). Le portail
P4 compte ces inscriptions par canal.

## Positioning

Le pas-à-pas ne invente rien : chaque étape reprend les traits de la case, et à la fin toute l'encre est
dessinée. Des repères et des contrôles placent les proportions avant le contour, donc l'erreur se voit tout
de suite. Ce n'est ni un cours de dessin générique ni une image générée : c'est le plan de construction
de **la** case que le visiteur veut dessiner, avec guidage maximal (pas d'apprentissage progressif).

## Operating Context

- Le visiteur dessine au crayon sur papier, la case à côté ; un pas-à-pas avance d'écran en écran.
- La forme des pas-à-pas déjà faits (Goku v2 et Itachi, `docs/cadrage/test-goku/`, `docs/cadrage/test-aveugle-itachi/`)
  est réutilisable, **sans leurs dessins** : cadre mesuré en cm avec ses tiers, repères lettrés (A à K) en
  couleur, masses et volumes de construction, contrôles (rapports et alignements à vérifier), images
  cumulatives côté modèle et côté feuille, numérotation des étapes (« 03 Les repères clés »).
- Les seuls dessins publiables sont ceux de l'exemple sous CC BY 4.0 (David Revoy) : `site/exemple/`.

## Capabilities and Constraints

- Site statique dans `site/` : `index.html`, une feuille de style, un script sans dépendance, publié à la
  main sur GitHub Pages (ADR-0005). Aucun framework, aucune étape de build.
- Texte exact : `docs/specs/design.md`, adopté par Grégory. Les textes sont **figés** ; toute retouche
  (accroche, intertitres, bouton) est proposée et adoptée dans design.md avant d'être codée.
- Page en français seulement, `lang="fr"` (REQ-38). Aucun cookie (REQ-36). Aucune donnée de paiement (REQ-22).
- Aucun nom de série dans le texte, aucune case protégée, aucune page tirée d'une case protégée (REQ-33,
  no-go n° 3 du pitch). Assouplissement voulu par Grégory le 2026-12-02, **à écrire par lui dans
  docs/requirements.md** : des formes graphiques non figuratives (traits de construction, grille, repères,
  cadre et tiers) pourront s'ajouter à l'exemple.
- Aucune requête vers un tiers autre que Forminit (formulaire) et GoatCounter (audience) : polices et
  ressources hébergées dans `site/` (la mention RGPD ne nomme que ces deux services).
- L'aveu « Ce n'est pas encore ouvert, et rien ne vous sera demandé. » s'affiche au clic, avant le
  formulaire (REQ-21) : la page reste honnête, elle ne fait pas croire à une vente.
- Les tests de bout en bout (`tests/fausse_porte/`, pytest-playwright) figent textes, ordre et comportements.

## Brand Commitments

- Nom : « Pas-à-pas manga ». Texte impersonnel, ni « je » ni « nous » (décision D9).
- Crédit de l'exemple : David Revoy, CC BY 4.0, lien vers l'œuvre, non-association (REQ-32).
- Aucune identité visuelle n'existe encore (décision D11 : feuille de style minimale).

## Evidence on Hand

- Quatre étapes réelles du moteur figé sur l'exemple : `site/exemple/etape-03.jpg`, `-05`, `-06`, `-08`.
- La note de l'exemple : « réussie », 8 étapes sur 8, 4 contrôles sur 4, 3 parties sur 3.
- Aucun témoignage, aucun client, aucun chiffre d'usage : rien de tel ne doit être inventé.

## Product Principles

1. Honnêteté d'abord : la page mesure une intention, elle ne vend pas et le dit.
2. Montrer la méthode plutôt que la promettre : l'exemple réel est la preuve.
3. Exactitude des mesures : rien sur la page ne doit fausser ce que P4 compte.
4. Rien d'inventé, ni dans les pas-à-pas ni dans la page.

## Accessibility & Inclusion

Lisible sur téléphone comme sur ordinateur ; formulaire utilisable au clavier, messages annoncés
(`role="alert"`).
