# Proposition — jalon M2 : la fausse porte en teaser, avant la diffusion (C2)

> Proposition de l'agent (2026-12-02), à adopter par Grégory dans `docs/plan/plan.json` et dans les
> fichiers qui lui appartiennent. Une ligne par session, tests d'abord.

## Changements de specs à faire par Grégory (première ligne, humaine)

1. **REQ-33** (`docs/requirements.md`), proposition de nouveau texte :
   « La fausse porte ne doit contenir aucune case protégée, aucune page tirée d'une case protégée ni
   aucun nom de série dans son texte. Le seul dessin figuratif de la page est l'exemple ; des formes
   graphiques non figuratives (guides, grille, cadre et tiers, marques de coupe, gouttières, repères
   lettrés, coches) peuvent l'accompagner. »
   CA-33 suit : le test refuse toujours toute autre image (`img`, `picture`, `background-image` qui
   charge une image, `content: url()`), mais accepte les SVG en ligne faits seulement de traits, de
   rectangles et de texte. (Aujourd'hui il refuse tout `svg`.)
2. **design.md** : une section « Identité visuelle » reprenant le brief (`brief.md` §3 à §5), la fin de
   la décision D11, et les propositions de texte T1 à T4 retenues.
3. **ADR ?** Les polices hébergées dans `site/` et le mouvement sans bibliothèque restent dans ADR-0005
   (page statique, script sans dépendance) : pas de nouvel ADR, sauf avis contraire.

## Lignes

| Id | Message | Contenu | Vérification |
|---|---|---|---|
| M2.1 | `docs: adopt the teaser direction` | **Humain (gate K)** : Grégory adopte REQ-33/CA-33 modifiés, la section « Identité visuelle » et T1–T4 dans design.md, puis ce plan. | `grep -n "Identité visuelle" docs/specs/design.md` ; `verify.mjs` vert |
| M2.2 | `feat: refuse an invalid price and block double sends` | design.md §1.9 et §2 : « Prix accepté » non numérique ou négatif refusé avec son message, sans requête (REQ-39, D13) ; état « Envoi en cours » (champs et bouton inactifs, libellé « Envoi en cours… »), un seul envoi par clic, retour à l'état actif sur échec (REQ-35). Lève le BLOCK du checkpoint J. | `uv run --frozen pytest tests/fausse_porte` ; `verify.mjs` vert |
| M2.3 | `feat: bring the avowal into view and announce each state` | Au clic, défilement jusqu'à l'aveu et focus dessus (F1) ; `aria-expanded` sur « Commander » (F18) ; champs fautifs en `aria-invalid` et focus sur le premier (F10) ; confirmation annoncée (F11) ; textes alternatifs T1 (F7). | idem |
| M2.4 | `feat: dress the fake door as a manuscript page` | Identité du brief : jetons de couleur, polices hébergées dans `site/`, composition en planche (grande case d'accroche, planche de l'exemple, cartouche de l'offre, aveu en case), grille, cadre, tiers, marques de coupe et repères lettrés en SVG non figuratif ; formulaire regroupé (T2), RGPD compacte ; images plus grandes avec lien pleine taille, `width`/`height`, `loading="lazy"` (F4–F6, F8, F9, F12–F14, F16, F17, F19). Captures 390 et 1440 relues ; `impeccable detect` sans constat. | idem, plus captures dans la note de progrès |
| M2.5 | `feat: pencil then ink the page as it is read` | Mouvement du brief §5 : guides bleus tracés puis encrage à l'arrivée, au défilement des cases et à l'ouverture de l'aveu ; `prefers-reduced-motion` respecté ; aucun retard sur l'aveu ni le bouton ; aucune bibliothèque. Relecture `impeccable-motion-reviewer`. | idem ; test : avec mouvement réduit, aveu et bouton visibles sans attente |
| M2.6 | `docs: republish the teaser` | **Humain (gate L)** : Grégory relance le workflow Pages, vérifie la page publiée (empreinte = `site/index.html`), fait un envoi réel de test vers Forminit puis le supprime, avant C2. | `curl` de la page ; envoi de test vu dans Forminit |

Dépendances : M2.2 à M2.5 dépendent de M2.1 ; M2.4 avant M2.5 ; M2.6 dépend de M2.5.
M2.2 et M2.3 peuvent se faire avant ou en parallèle de M2.4 (mêmes fichiers : séquentiel conseillé).

## Risques

- La passe visuelle peut casser des tests qui figent l'ordre ou la structure (`tests/fausse_porte/`) :
  ils restent la référence ; un test qui gêne se discute, il ne se plie pas.
- Poids sur téléphone : deux polices au plus, en `woff2`, sous-ensemble latin ; les images restent les
  plus lourdes.
- Le mouvement ambitieux est la ligne la plus risquée pour l'accessibilité : relecture dédiée.
