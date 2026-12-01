# CONTEXT.md — domain language of Pas-à-pas manga

A domain term has **one** name in code, used everywhere (types, tables, routes, events, tests). On
screen, keep the wording of the design specification. A new term enters this file before it enters
the code, in the same commit.

Les noms dans le code reprennent les clés françaises du format d'analyse
(`docs/cadrage/test-aveugle-itachi/SCHEMA.md`), en `snake_case` sans accent (source : conversation 2026-11-30).

## Glossary

### Le dessin et l'analyse

| In the product | In the code | Note |
| --- | --- | --- |
| Case | `case` | L'image source, une case de manga en noir et blanc. Synonymes écartés : image, planche. |
| Zone à omettre | `a_omettre` | Polygones de la case que le pas-à-pas ne dessine pas (texte, décor). |
| Personnage | `personnage` | Ce qu'on dessine : l'intérieur des polygones du personnage, hors zones à omettre. |
| Encre | `encre` | Les pixels noirs de la case (seuil sur le gris). Le code actuel dit `ink`. |
| Aplat | `aplat` | Zone d'encre pleine d'au moins 250 px après ouverture morphologique (seuil de `couches.py`). |
| Morceau d'aplat | `morceau` | Une des parties disjointes d'un aplat coupé par une ligne de séparation. |
| Trait | `trait` | Encre qui n'est pas un aplat. Le code actuel dit `lines`. |
| Hachure | `hachure` | Trait court et isolé (diagonale de moins de 22 px). Synonymes fusionnés : petit trait (`garder_petits_traits` du format), `small` dans le code actuel. |
| Partie | `partie` | Un geste cohérent du croquis (œil, mèche, avant-bras…), défini par des polygones. |
| Ligne de séparation | `separation` | Polyligne déclarée par l'analyse qui coupe un aplat entre deux parties. Champ `separations`. Synonyme écarté : coupe. |
| Repère | `repere` | Point de la pose, en pixels de la case, avec un identifiant et un nom. |
| Cadre | `cadre` | Rectangle de la case reproduit sur la feuille, avec sa taille en cm. |
| Échelle | `echelle` | Pixels de la case par cm de feuille, tirée du cadre. |
| Analyse | `analyse` | Le fichier produit par l'IA : cadre, repères, volumes, contrôles, parties, lignes de séparation. |
| Format d'analyse | `SCHEMA.md` | La description du format d'analyse, livrée avec le moteur et remise à l'IA. |
| Dossier d'analyse | `dossier_analyse` | Le dossier où tourne une analyse : la case, la consigne, les principes, le format d'analyse, les outils et le moteur. |
| Moteur | `moteur` | Le code qui tire le pas-à-pas d'une analyse, sans rien décider. |
| Moteur figé | `moteur-fige-<n>` (étiquette) | Le moteur étiqueté à la fin de B1, utilisé pour toutes les analyses. |
| Étape | `etape` | Un écran du pas-à-pas. |
| Pas-à-pas | `pas_a_pas` | La page de toutes les étapes. |
| Pixel d'encre non dessiné | `encre_non_dessinee` | Pixel d'encre du personnage qu'aucune étape ne dessine. Synonyme écarté : « encre non couverte ». |
| Grille | — | La grille de notation de Grégory (A1), qui juge les étapes d'une analyse. |
| Note | — | Le résultat de la grille pour une analyse. « L'exemple noté » est un extrait du pas-à-pas de l'exemple, accompagné de sa note. |

### Le coût

| In the product | In the code | Note |
| --- | --- | --- |
| Session | `session` | Une conversation de Claude Code, écrite dans un journal. |
| Journal | `journal` | Fichier d'une session ou d'un sous-agent, une ligne par événement. |
| Dossier de travail | `cwd` | Le dossier depuis lequel la session a été lancée, noté sur chaque ligne du journal. |
| Dossier de journaux | `dossier_journaux` | `~/.claude/projects/`, où Claude Code écrit les journaux ; parcouru par le script de coût. |
| Sous-agent | `sous_agent` | Agent lancé par une session ; son journal est séparé. |
| Requête | `requete` | Un appel au modèle, identifié par `requestId`. |
| Catégorie de tokens | `categorie` | Entrée, sortie, lecture de cache, écriture de cache à 5 min, écriture de cache à 1 h. |
| Tarif | `tarif` | Prix en $ par million de tokens, pour un modèle et une catégorie. |
| Table des tarifs | `table_tarifs` | Les tarifs, avec leur date et leur source. |
| Coût estimé | `cout_estime` | Somme des tokens × tarifs, en dollars US ; une estimation, pas un montant payé. |
| Script de coût | `pas-a-pas-cout` (commande), `pas_a_pas.cout` | Lot A4. |

### La stabilité

| In the product | In the code | Note |
| --- | --- | --- |
| Script de stabilité | `pas-a-pas-stabilite` (commande), `pas_a_pas.stabilite` | Lot B5. |
| Paire | `paire` | Un repère de chaque analyse, appariés par le script de stabilité. Les « repères communs » du pitch. |
| Stable / instable | `stable` (booléen) | Conclusion du script de stabilité : au moins 80 % des paires à moins de 0,5 cm. |

### La fausse porte

| In the product | In the code | Note |
| --- | --- | --- |
| Fausse porte | `site/` | La page statique qui présente l'offre sans la vendre (lot C1). |
| Visiteur | — | Une personne qui ouvre la fausse porte. |
| Visite | — | Une arrivée sur la fausse porte, comptée par GoatCounter en visiteurs uniques, pas en pages vues (source : conversation 2026-11-30). |
| Promesse | `promesse` | Le texte qui dit ce que fait le service. |
| Exemple | `exemple` | La case Pepper&Carrot sous CC BY 4.0, notée avec la grille avant publication. |
| Aveu | `aveu` | « Ce n'est pas encore ouvert, et rien ne vous sera demandé. » |
| Formulaire | `formulaire` | Les champs de l'inscription, la mention RGPD et le consentement. |
| Case voulue | `case_voulue` | Champ libre : la case que le visiteur voudrait dessiner (série, scène). |
| Prix accepté | `prix_accepte` | Champ : le prix que le visiteur accepterait, nombre libre en euros. |
| Abonnement payant à une IA | `abonnement_ia` | Champ : `claude`, `chatgpt` ou `aucun`. |
| Provenance | `provenance` | Champ libre « D'où venez-vous ? », recoupement du canal. |
| Échange | `echange_20_min` | Case à cocher facultative : accepter un échange de 20 minutes avec Grégory. |
| Précisions | `precisions` | E-mail, case voulue, prix accepté, abonnement payant à une IA. |
| Consentement | `consentement` | Case à cocher obligatoire. |
| Inscription | `inscription` | Un formulaire envoyé et accepté par le service de formulaire. |
| Mention RGPD | `mention_rgpd` | Texte : service, lieu d'hébergement, but, date de suppression. |
| Service de formulaire | `service_formulaire` | Le prestataire gratuit qui stocke les inscriptions (ADR-0007). |
| Communauté | — | Un groupe de dessin où Grégory diffuse la fausse porte (C2). |
| Canal | `canal` | La provenance d'une visite ou d'une inscription : une communauté, `ledevnovice` (l'audience de Grégory) ou `direct` (sans lien de suivi). |
| Lien de suivi | `lien_suivi` | URL de la fausse porte avec `campaign` et `ref` (ADR-0006), un par canal. |
| Bilan | — | La fin de la semaine 6 : chiffres des portails et décision écrite. |

## Context map

Dépendances, de l'aval vers l'amont, sans cycle :

```
pas_a_pas.moteur     ──► pas_a_pas.analyse
pas_a_pas.stabilite  ──► pas_a_pas.analyse
pas_a_pas.cout           (indépendant)
site/                    (indépendant, aucun code Python)
```
