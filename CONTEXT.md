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
| Zone à omettre | `a_omettre` | Polygones de la case que le pas-à-pas ne dessine pas (texte, décor). Dans une analyse v2 (avec `elements`), l'encre qu'elle retire compte comme non dessinée (REQ-61). |
| Personnage | `personnage` | Le personnage principal : l'intérieur des polygones du personnage, hors zones à omettre. Les autres personnages sont des éléments de type `personnage` (appétit 2, proposé). |
| Couches | `couches` | Encre, aplats, traits et hachures de la case, calculés une fois par `calculer_couches`. Clés actuelles : `ink`, `aplats`, `lines`, `small`. |
| Encre | `encre` | Les pixels de la case plus sombres que 128, ou plus sombres de plus de 40 niveaux que le fond local (REQ-145). Le code actuel dit `ink`. |
| Fond local | `fond` | Le gris du papier autour de chaque pixel : la case sans ses traits sombres (fermeture morphologique), adoucie (REQ-145). |
| Noirceur | `noirceur` | L'opacité α d'un pixel de la case, de 0 (papier) à 1 (son gris le plus sombre), avec laquelle la feuille et le zoom peignent l'encre dessinée (REQ-146). Le fond y est le plus clair du fond local et du papier médian. |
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
| Pixel d'encre non dessiné | `encre_non_dessinee` | Pixel d'encre du personnage (appétit 1) ou de la case dans le cadre (appétit 2, analyse v2) qu'aucune étape ne dessine. Synonyme écarté : « encre non couverte ». |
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

### La vente (appétit 2, proposé le 2026-12-02)

| In the product | In the code | Note |
| --- | --- | --- |
| Élément | `element` | Une partie de la case à dessiner, en plus du personnage principal : `personnage`, `bulle`, `texte`, `onomatopee`, `decor`, `trame`, `effet`. Champ `elements` du format d'analyse v2. |
| Partie d'élément | `partie` (dans `elements[].parties`) | Un geste du croquis d'un élément (la tête de Sasuke, une ligne de texte), défini par des polygones (REQ-147). Même nom que la partie du personnage : même rôle. |
| Consigne par défaut | `CONSIGNES_PAR_DEFAUT` (`composer.py`) | L'outil et le texte qu'affiche l'étape de croquis d'un élément, ou d'une partie d'élément, qui ne les donne pas : ceux de son type (REQ-149). Un champ déclaré remplace seulement ce champ. |
| Finition d'un élément | — | L'étape « Repasser et noircir : <titre> » d'un élément : son trait repassé, puis ses aplats (REQ-148). Remplace « le reste de la case ». |
| Fidélité entière | — | Toute l'encre de la case dans le cadre est dessinée, éléments compris, sans pixel ajouté (porte M2). |
| Zone grossière | `zone` | Polygone, ligne ou point d'une analyse. Synonyme écarté : masque. Un masque au pixel est refusé (REQ-64). |
| Prétraitement | `pas_a_pas.pretraitement` | Calcul, avant le premier tour, des bulles, du masque du texte, des trames et des composantes. |
| Boucle d'analyse | `pas_a_pas.boucle` | L'analyse d'une case sur l'API, tour par tour, avec les outils du moteur. |
| Tour | `tour` | Une requête de la boucle d'analyse au modèle et sa réponse. Une requête de Claude Code reste une `requete` (coût, A4). |
| Plafond d'analyse | `plafond` | Les limites de tokens, de tours et de coût d'une analyse ; l'atteindre fait échouer l'analyse. |
| Délai d'analyse | `delai_analyse` | La durée maximale d'une analyse. |
| Analyse échouée | `echec` | Fin d'une analyse sans résultat : `refus`, `plafond` ou `delai`. |
| Acheteur | `acheteur` | L'adulte qui commande et paie. Synonymes écartés : client, utilisateur. |
| Commande | `commande` | Un achat d'un pas-à-pas pour une case, numérotée C-1, C-2… ; porte un état. |
| État de la commande | `etat` | `en_attente_paiement`, `en_analyse`, `en_relecture`, `livree`, `remboursee`, `abandonnee`. |
| Lien de la commande | `jeton` (dans l'URL) | L'adresse secrète de la page livrée d'une commande. |
| Page de vente | `site/` | La page qui présente l'offre et mène à la commande ; prend la suite de la fausse porte à l'ouverture. |
| Page de commande | `site/` | La page où l'acheteur choisit sa case, atteste, renonce et part payer. |
| Page livrée | `site/` | La page du lien de la commande : état, puis pas-à-pas dont le service a composé les images. |
| Images d'étape | `images_etape` | Les images des étapes d'une commande, composées par le moteur au contrôle, servies sous le lien de la commande, supprimées 30 jours après la livraison (ADR-0014). |
| Exemple complet | `exemple` | Tout le pas-à-pas de l'exemple Pepper&Carrot, montré sur la page de vente. |
| Recomposition | `recomposition` | Le moteur qui compose l'encre des étapes dans le navigateur, à partir de la case de l'acheteur (porte M1, échouée le 2026-12-08 ; ne reste que la trace de M3). Synonyme écarté : rendu. |
| Téléphone de référence | — | Le téléphone sur lequel REQ-52 a été mesurée (vivo Y33s, M3.11). |
| Attestation | `attestation` | Case cochée par l'acheteur : source licite, usage privé, majorité. |
| Renoncement | `renoncement` | Case non pré-cochée : exécution immédiate et renoncement au droit de rétractation. |
| Contrôle automatique | `controle` | Vérification d'une analyse avant livraison : format, toute l'encre, aucun pixel ajouté. |
| Relecture | `relecture` | Décision de Grégory sur une des 20 premières commandes : livrer ou rembourser. |
| Commande de relecture | `pas-a-pas-relecture` (commande), `pas_a_pas.relecture` | L'outil local de la relecture. |
| Livraison | `livraison` | Le passage d'une commande à l'état `livree` : la page livrée montre les images d'étape. |
| Remboursement | `remboursement` | Le remboursement de 9,99 € d'une commande, avec sa raison. |
| Fonction de rétractation | `retractation` | Le lien « Se rétracter du contrat ici » et son formulaire. |
| Mention IA | `mention_ia` | « Réalisé avec l'aide d'une IA (Anthropic Claude) » et la métadonnée lisible par machine. |
| Adresse de retrait | — | L'adresse où un ayant droit demande un retrait. |
| Session de paiement | `session_paiement` | La session Stripe Checkout d'une commande ; elle expire si l'acheteur ne paie pas. |
| Prestataire de paiement | — | Stripe (ADR-0012). |
| Porte | — | Une mesure qui décide de la suite : M1 (recomposition), M2 (fidélité entière), M3 (coût). |
| Masque du texte | `masque_texte` | Produit du prétraitement : où se trouve le texte des bulles. Interne au service, jamais livré. |
| Composante | `composante` | Ensemble connexe de pixels d'encre, calculé par le prétraitement. |
| Boîte englobante | `Boite` | Le plus petit rectangle qui contient une bulle, une trame ou une composante, bornes comprises, en pixels de la case. Produit du prétraitement. |
| Service | `pas_a_pas.service` | Le programme sur l'instance : pages, API, analyses, paiements, e-mails. Synonyme écarté : serveur (le matériel). |

## Context map

Dépendances, de l'aval vers l'amont, sans cycle :

```
pas_a_pas.moteur     ──► pas_a_pas.analyse
pas_a_pas.stabilite  ──► pas_a_pas.analyse
pas_a_pas.cout           (indépendant)
site/                    (indépendant, aucun code Python)

Appétit 2 (proposé) :
pas_a_pas.service    ──► commande, boucle, moteur, analyse
pas_a_pas.boucle     ──► pretraitement, moteur, analyse, cout
pas_a_pas.relecture  ──► (le service, par SSH)
site/                ──► (le service, par HTTP)
pas_a_pas.commande, pas_a_pas.pretraitement   (indépendants)
site/livree/ (Pyodide, trace de M3) ──► moteur, analyse
```
