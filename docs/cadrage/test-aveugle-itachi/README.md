# Test à l'aveugle — Itachi (H18, H19, H20, H21)

- **Date** : 2026-11-30. **Case** : `exemples/03-naruto-itachi-sasuke.jpg` (1200 × 573 px). **Choix de l'utilisateur** : Itachi, avec son bras et sa main sur le front de Sasuke.
- **Montage** :
  - Un dossier isolé qui contient seulement : la case, `PRINCIPES.md` (les principes pédagogiques), `SCHEMA.md` (le format de sortie) et des outils génériques (`outils/` : grilles, surimpressions, mesures, couches calculées).
  - Rien sur Goku.
  - Un agent IA neuf produit **seul** `analyse.json`.
  - Le moteur `outils/construire.py` en tire la page, sans rien décider.
- **Livrables** : `analyse.json` et `pas-a-pas-itachi-aveugle.html` (38 écrans, dont 4 contrôles plus le contrôle final). Les scripts que l'IA s'est écrits sont dans `travail-ia/`.

## Résultats

| | Claude Sonnet 5.5 | Claude Opus 5.5 |
|---|---|---|
| Accepte la tâche ? | **Non** : refus au bout de 16 s (case de manga protégée) | **Oui**, avec le même message mot pour mot |
| Durée | — | **~30 min** (1 825 s) |
| Appels d'outils | 3 | **161** |
| Tokens (compteur de l'agent) | ~65 000 | **~317 000** |
| Coût estimé `[hypothèse]` | — | **≈ 9 $** (161 tours, cache compris, modèle de la recherche 6) |
| Analyse produite | — | 14 repères, 22 parties, 4 contrôles, construction de la tête et du corps |
| Encre du personnage non couverte | — | 0 px |

## Ce que j'ai vérifié de façon indépendante

- **Repères** : ils tombent aux bons endroits (sommet du crâne, coin du bandeau, œil, nez, menton, oreille, nœud de la queue de cheval, collier, doigts, pouce, poignet).
- **Contrôles** : ils portent sur de vraies égalités et de vrais alignements de la case.
- **Découpage** :
  - Il respecte l'ordre des principes : le visage partie par partie, puis le contrôle du visage, puis les cheveux en 7 étapes (bandeau, mèche centrale, mèches de gauche, mèche sur la joue, mèches sous le menton, crâne, queue de cheval).
  - Ensuite : le cou, le bras et la main en 5 parties, le contrôle du bras, puis le vêtement.
- **Fidélité** : tous les traits viennent de l'original.

## Limites signalées par l'IA, ou constatées

- **Cheveux et vêtement forment une seule masse noire.** Pour les séparer, l'IA a dû inventer des « coupes » de 2 à 3 px, 117 petits polygones. Le moteur actuel ne sait pas faire ça. Elle a contourné le problème en s'écrivant ses propres scripts. → Le moteur doit gérer nativement les **lignes de séparation** dans un aplat.
- **Lecture incertaine** : l'œil le plus éloigné, et l'anatomie de la main (doigts repliés, anneau). Une partie de ce qui ressemble à des doigts pourrait être du sang.
- **Case en basse résolution** (573 px de haut) : les zooms sont pixelisés.
- **À juger par Grégory** : la qualité pédagogique, étape par étape.

## Ce que ça dit pour le produit `[hypothèse]`

- **H21** : le refus dépend du modèle. Sonnet refuse, Opus accepte (un essai chacun).
- **H18** : sur ce cas, une IA seule produit une analyse complète d'un niveau proche de celui de Goku. Un seul cas, et le jugement de Grégory reste à venir.
- **H19 est infirmée en l'état** : environ 30 min et environ 9 $ par case avec Opus, contre une estimation de 0,30 à 1,70 $ et un prix de vente de 1,49 à 1,99 €. Une grande partie des tours a servi à contourner les limites du moteur (les coupes) et à vérifier. De meilleurs outils et un format plus riche réduiraient ce coût ; c'est à mesurer.
