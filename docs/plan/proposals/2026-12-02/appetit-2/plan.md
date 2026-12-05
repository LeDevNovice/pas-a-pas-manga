# Proposition de plan — appétit 2 : vendre le pas-à-pas d'une case (2026-12-02)

> Proposition de l'agent, à relire et adopter par Grégory. Les lignes sont dans `plan.json` (même schéma
> que `docs/plan/plan.json`, jalons M3 à M9 à ajouter à la suite de M2). `docs/plan/plan.json` n'est pas
> touché. Adoption : `HARNESS_PLAN_EDIT=1 HARNESS_HUMAN=1`.
> Sources : product.md §1.1, §3.5 à §3.10, CA-50 à CA-136 ; technical.md §1.1-1.2, §2.1, §4.7 à §4.12,
> §5.1, §6.1, §7.1 ; requirements.md REQ-50 à REQ-136 ; ADR-0008 à ADR-0013 ; CONTEXT.md ;
> docs/cadrage/appetit-2/03-pitch.md §3 ; questions.md.

## 1. Écarts relevés avant de planifier

Aucun ne bloque la planification. Chacun est traité par une ligne, ou posé comme question.

| # | Écart | Traitement |
|---|---|---|
| G1 | **Collision de noms** : les portes du pitch s'appellent M1, M2, M3, et les jalons M0 à M2 du plan sont pris (`planIdPattern` `M\d+\.\d+`). | Jalons M3 à M9. Chaque titre nomme sa porte : le jalon **M3** porte la **porte M1**, **M4** la porte M2, **M5** la porte M3. |
| G2 | **Le cœur du moteur lit des fichiers** : `couches.py` lit `case.jpg` et écrit `couches.npz`, `Moteur` relit `couches.npz`, `construire.py` lit `case.jpg` au chargement du module, et la police vient de `/usr/share/fonts`, qui n'existe pas dans Pyodide. technical.md §2.1 et ADR-0009 exigent un cœur sans fichier. | Deux lignes `refactor:` (M3.5, M3.6), fixées par des tests de caractérisation ; la police est livrée dans le paquet. |
| G3 | **Les versions du poste et de Pyodide diffèrent** : uv.lock porte OpenCV 5.1.0.95 (Pillow 13.0.0, NumPy 2.5.5, SciPy 1.18.1) ; ADR-0009 relève OpenCV 4.11.0.86 dans Pyodide. L'identité au pixel (CA-50) en dépend, et le texte rendu par Pillow dépend aussi de la version de FreeType. | M3.4 épingle sur le poste les versions du `pyodide-lock.json` officiel. Si un test de caractérisation change avec une version plus ancienne, l'agent s'arrête et le signale. Le risque FreeType est mesuré par M3.9 et tranché par la porte M1. |
| G4 | **L'exemple n'est pas dans le dépôt** : la case Pepper&Carrot et son analyse complète sont dans `~/analyses/exemple` ; `site/exemple/` n'a que quatre étapes. CA-50 et CA-80 ont besoin des deux. | M3.3 (humain, comme M1.21) : la case CC BY 4.0, son analyse et le crédit entrent dans `tests/donnees/exemple/`. |
| G5 | **CA-50 nomme la case de test entière**, qui demande le format v2 (M2). | CA-50 en deux temps : case synthétique de l'appétit 1 et exemple en M3.9 (porte M1), case de test entière en M4.6. |
| G6 | **Page de vente et fausse porte dans `site/`** (ADR-0008 garde `site/`) : remplacer `site/index.html` casserait les tests de REQ-20 à REQ-39, et on ne supprime pas de test. | **Nouvelle question Q22**, tranchée en M6.1. Proposé : les nouvelles pages ont leurs propres fichiers dans `site/`, le service sert la page de vente à la racine du domaine, et la fausse porte garde ses fichiers et ses tests jusqu'à M8.3 et M8.4. |
| G7 | **Sauvegarde de la base** : ADR-0010 la met à la charge de Grégory sans destination ni durée ; une sauvegarde garde l'e-mail au-delà de REQ-127 tant qu'elle n'est pas purgée. | **Nouvelle question Q23**, tranchée en M6.1, avant M6.7. |
| G8 | Plusieurs fichiers appartiennent à Grégory : `.github/` (Pyodide en CI), specs, exigences et ADR (décisions). | Lignes humaines M3.8, M3.2, M4.1, M5.1, M6.1, M6.2, M7.7, M8.3. |
| G9 | **Dépendances que les ADR ne nomment pas** : le SDK `stripe` (ADR-0012 dit « Stripe Checkout ») et la bibliothèque ASGI (ADR-0010 laisse le choix à la ligne). | Nommés dans M6.13 et M6.6 : adopter ces lignes vaut accord. Le SDK `anthropic` est nommé par ADR-0011. |
| G10 | Le commit dd0a0bc adopte les specs, mais ADR-0008 à ADR-0013 sont encore « Proposed ». | À passer en « Accepted » par Grégory (ADR-0009 seulement après la porte M1). |
| G11 | La traçabilité (`requirements-check`) exige un test pour chaque REQ cité par une ligne terminée, lignes humaines comprises. | Les lignes humaines citent des CA et des questions, pas des REQ. REQ-52 a un test qui le nomme (M3.10), mais la limite de 30 s se mesure à la main (technical.md §5.1). |

## 2. Jalons et calendrier

| Jalon | Semaines | Porte (humanGate de fin) | Contenu |
|---|---|---|---|
| **M3** — porte M1 | 1 | R | Moteur sans fichier, versions alignées sur Pyodide, composition dans Chromium identique au pixel, mesures sur Itachi et sur le téléphone de référence. En parallèle : micro-entreprise et Stripe en test (M3.1). |
| **M4** — porte M2 | 2-3 | V | Format v2 (éléments), toute l'encre du cadre, ordre des étapes, prétraitement, identité dans le navigateur sur la case de test entière ; notation de quatre cases sur le poste. |
| **M5** — porte M3 | 4 | Z | Boucle d'analyse sur l'API (modèle simulé dans les tests), outils, plafond, délai, refus, coût ; clé d'API ; mesure sur cinq cases ; valeurs définitives de Q4. |
| **M6** — service, jusqu'au paiement | 5 | AF | Décisions, design des pages et des e-mails, squelette du service (pages, commande, lien), **déployé dès la semaine 5** (fichiers de déploiement, sauvegarde, domaine, instance : Q15), empreinte, page de commande, attestations, Stripe Checkout, webhooks, e-mail de confirmation, médiateur et Stripe réel, textes légaux, page de vente. |
| **M7** — service, jusqu'à la livraison | 6 | AH | Ouvrier d'analyse, contrôle automatique, relecture des 20 premières, commande de relecture, 24 h et redémarrage, page livrée qui compose, seuil d'empreinte, case redonnée, rétractation, purge à deux ans. |
| **M8** — recette et ouverture | 7-8 | AM (« page ouverte et conforme ») | Redéploiement avec la clé d'API et Stripe en mode réel, recette (3 analyses réelles, une commande d'un proche), sort de la fausse porte, ouverture. |
| **M9** — observation | 9-12 | AN (« ≥ 1 commande d'un inconnu ») | Bilan et décision. |

**Série imposée.** M3, M4 et M5 s'enchaînent sans `dependsOn` entre eux : chaque ligne dépend de la
précédente, et chaque jalon finit par sa porte humaine. M6.1, première ligne du service, dépend
explicitement de M5.9 (porte M3).

**Démarches humaines aux semaines du calendrier.** Elles portent `dependsOn` et `touches` (leur seule
note) pour être prêtes dès que possible sans bloquer le code :

| Ligne | Démarche | Prête après | Semaine visée |
|---|---|---|---|
| M3.1 | Micro-entreprise, Stripe en test | M2.6 (tout de suite) | 1, premier jour |
| M5.7 | Clé d'API avec limite de dépense | M4.10 | 4 |
| M6.16 | Médiateur, Stripe en mode réel | M3.1 et le SIRET | 4 (dès le SIRET) |
| M6.17 | Mentions, CGV, confidentialité, registre CNIL | M6.4, M6.16 | 5-6 |
| M6.8 | Domaine, e-mail transactionnel (DNS) | M5.9 | 5 |
| M6.9 | Instance, déploiement du squelette | M6.7, M6.8 | 5 (Q15) |
| M8.1 | Redéploiement : clé d'API, Stripe réel | M7.11, M6.16 | 7 |
| M8.2 | Recette | M8.1 | 7 |
| M8.5 | Ouverture | M8.4 | 8 |

## 3. Les questions ouvertes deviennent des lignes de décision

La plupart sont tranchées depuis le 2026-12-02 (§3 bis) : leur ligne humaine sert alors à reporter la
décision dans les fichiers de Grégory (specs, exigences, ADR), avant la ligne qui en a besoin.

| Question | Ligne de décision | Avant la ligne qui en a besoin |
|---|---|---|
| Q5 téléphone de référence | M3.2 | M3.10, M3.11 |
| Q7 ordre des éléments, Q8 zones grossières | M4.1 | M4.2 à M4.4 (Q8 est mesurée en M4.9) |
| Q3 repli après refus, Q4 plafond et délai provisoires | M5.1 | M5.4 ; valeurs définitives à la porte M5.9 |
| Q1, Q2, Q14, Q15, Q19, **Q22**, **Q23** | M6.1 | M6.5 et suivantes, M6.7 |
| Q9, Q10, Q11, Q12, Q17, Q20, Q21 | M6.2 | M6.3 (design), puis les pages et les e-mails |
| **Q16** design des pages et des e-mails | M6.3 (proposition) → M6.4 (adoption) | M6.11, M6.18, M7.6 et chaque e-mail |
| Q18 facture | M6.17 | Les CGV |
| Q6 seuil d'empreinte | M7.7 | M7.8 |
| Q13 sort de la fausse porte | M8.3 | M8.4 |

**Q22 (nouvelle)** : où vit la page de vente par rapport à la fausse porte, et que deviennent REQ-20 à
REQ-39 et leurs tests jusqu'à l'ouverture ? Tranchée : des fichiers distincts dans `site/`, la page de vente
servie à la racine du domaine, la fausse porte inchangée sur GitHub Pages jusqu'à M8.4.

**Q23 (nouvelle)** : où et combien de temps garder les sauvegardes de la base, qui contiennent les
e-mails ? Tranchée : une copie nocturne hors de l'instance, gardée 7 jours (§3 bis).

## 3 bis. Décisions prises avec Grégory le 2026-12-02

Ma recommandation, retenue à chaque fois, avec l'argument et ce que la recherche a apporté.

| Question | Décision | Argument |
|---|---|---|
| G3 versions | Aligner le poste sur Pyodide ; si un test de caractérisation change, diff d'images, revue, puis nouvelle référence dans un `refactor:` séparé (M3.4). | La référence, c'est ce que le moteur doit dessiner, pas une version d'OpenCV. La seule roue OpenCV de Pyodide relevée est en 4.11.0.86 (cp314) [1] ; le poste a 5.1. |
| Q22 page de vente | Fichiers distincts dans `site/` ; vente servie à la racine du domaine ; fausse porte et tests intacts jusqu'à M8.4. | On ne casse pas des tests verts pour une page ouverte en semaine 8. |
| Q2 envoi de la case | Avant la redirection vers Stripe ; supprimée à l'expiration de la session. | Un onglet fermé après paiement ne bloque pas l'analyse. Coût : une case non payée en RAM le temps de l'expiration minimale de Checkout (30 min, à revérifier en M6.13). |
| Q14 relecture | Copie SSH temporaire. | Les deux voies mettent la case sur le poste ; SSH n'ouvre aucune route d'administration sur le web. |
| Q4 plafond (M3) | 6 $ et 30 min ; arrêt si les deux premières analyses dépassent 4,5 $. | Au plafond de 6,7 $, cinq analyses (~33,5 $) videraient les ~35 € du budget d'API avant la recette. |
| Q3 refus | Aucun repli vers un autre modèle. | Un modèle non mesuré à la grille, contre « remboursé, jamais contourné ». |
| Q19 redémarrage | Remboursement ; on ne déploie que lorsque aucune commande n'est en analyse ni en relecture (`pas-a-pas-relecture etat`, M7.4). | Pendant les 20 premières commandes, une relecture peut attendre 24 h : chaque déploiement rembourserait ces commandes. |
| Q23 sauvegardes | Nocturne, hors de l'instance, gardée 7 jours. | Sans sauvegarde, une panne perd les analyses qui servent la garantie de deux ans ; 7 jours bornent la suppression effective de l'e-mail. |
| Q9 couleur | Une image nettement colorée est refusée avant le paiement (nouvelle règle à écrire). | Les aplats colorés deviennent des gris foncés comptés comme encre : contrôle en échec, ~4 $ d'API et 0,40 € de frais perdus. |
| Q11 rétractation après renoncement | Accusé automatique ; remboursement commercial si la commande n'est pas livrée, rappel du renoncement sinon. | La fonction en ligne est obligatoire depuis le 19 juin 2026 (directive 2023/2673, ordonnance n° 2026-2) [2] ; un litige Stripe coûte plus que la vente. L'accusé sur support durable reste à vérifier sur Légifrance. |
| Q12 mention IA | Mention visible, balise meta, mention imprimée en pied de page ; à revoir avec les lignes directrices de la Commission. | L'article 50(2) vise le fournisseur du système, et externaliser la technique ne transfère pas l'obligation [3] ; vendre un service bâti sur Opus fait probablement de Grégory un fournisseur (inférence, pas un avis juridique). |
| Q18 facture | Pas de facture d'office ; note sur demande, « TVA non applicable, art. 293 B du CGI » ; dit dans les CGV. | Note obligatoire pour un particulier seulement à partir de 25 € TTC (arrêté n° 83-50/A de 1983) [4], à vérifier sur le texte officiel. |
| Q15 instance | Squelette déployé dès la semaine 5 (M6.7 à M6.9). | Les surprises d'un premier déploiement ne doivent pas tomber la semaine de la recette ; coût : 2 à 3 € de plus, dans le poste de 0 à 5 €. |
| Q5 téléphone | Un Android de milieu de gamme de 2022-2023 (4 à 6 Go) ; modèle à nommer en M3.2. | La mémoire pour une case de 4 000 px est le vrai risque (H26) ; un haut de gamme rendrait la porte trop optimiste. |
| Q7 ordre des éléments | Déclaré par l'analyse dans `sequence_croquis`. | L'ordre pédagogique dépend de la case ; mécanisme existant ; la grille de M4.9 le juge. |
| Q13 fausse porte | Redirection vers le domaine, un seul e-mail aux inscrits, puis suppression de leurs adresses. | Le consentement couvrait « prévenir de l'ouverture », pas une relance. |

**Vérifications sur source officielle, 2026-12-05.**

| Point | Constat | Source |
|---|---|---|
| Versions de Pyodide (G3, M3.4) | Pyodide 314.0.8 (dernière stable), Python 3.14.2 : OpenCV 4.11.0.86, NumPy 2.4.6, Pillow 12.2.0, SciPy 1.18.0. Les quatre versions du poste descendent. | [pyodide-lock.json v314.0.8](https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide-lock.json) |
| Expiration d'une session Checkout (Q2) | « anywhere from 30 minutes to 24 hours after Checkout Session creation », 24 h par défaut : 30 min confirmées. | [Stripe API, sessions/create](https://docs.stripe.com/api/checkout/sessions/create) |
| Accusé de rétractation (Q11) | Art. L221-21 en vigueur depuis le 19 juin 2026 (ordonnance n° 2026-2) : le professionnel « communique, sans délai, au consommateur un accusé de réception de la rétractation sur un support durable ». L'article ne fixe pas son contenu (décret n° 2026-3 non lu). L'e-mail de REQ-133 suffit comme support durable. | [Légifrance, L221-21](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053310520) |
| Note de prestation (Q18) | Arrêté n° 83-50/A, art. 1 (version du 15 juillet 2010) : note obligatoire si le prix est ≥ 25 € TTC ; en dessous, remise si le client la demande. 9,99 € : pas de note d'office confirmé. | [Légifrance, arrêté 83-50/A](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000032459194) |

**Décisions du 2026-12-05** (recommandation de l'agent, retenue par Grégory).

| Question | Décision | Argument |
|---|---|---|
| Q1 conservation | Deux ans après la livraison. | Durée de la garantie de conformité d'un contenu numérique fourni en une fois (ordonnance n° 2021-1247) ; durée jugée proportionnée par la CNIL ; plus court empêcherait la mise en conformité, sans limite ne se justifie pas au RGPD. |
| Q10 e-mail « prêt » | Oui. | Livraison jusqu'à 24 h : sans e-mail, l'acheteur croit sa commande perdue ; une contestation coûte plus que la vente ; un gabarit de plus seulement. |
| Q17 langue | Français seulement. | Loi Toubon : le français est obligatoire de toute façon ; l'anglais doublerait les textes et attirerait des acheteurs britanniques (TVA due au Royaume-Uni dès la première vente pour un vendeur non établi) ; la diffusion est francophone. |
| Q20 relecture | E-mail à Grégory. | Même service d'e-mail, aucune dépendance ; un oubli coûte un remboursement à 24 h (~4 $ d'API et les frais Stripe). |
| Q21 noms de série | Permis sur la page livrée ; REQ-94 tenue par construction (gabarits fixes, jamais de texte de l'analyse dans un e-mail). | Interdire partout est invérifiable (aucune liste exhaustive) ; page privée, sans image sans la case gardée sur l'appareil ; risque faible selon la recherche (message privé et descriptif). |
| Q5 téléphone | vivo Y33s (2021, Helio G80, 8 Go). | Celui de Grégory, aucun achat ; processeur plus lent que la cible, donc porte M1 plus sévère sur les 30 s. |

Restent ouvertes, mesurées par leur ligne : Q6 (M7.7), Q8 (M4.9).

Sources :
[1] [Pyodide sur Anaconda, opencv-python](https://anaconda.org/channels/pyodide/packages/opencv-python/files) ;
[2] [economie.gouv.fr, droit de rétractation](https://www.economie.gouv.fr/particuliers/vente-distance-droit-retractation),
[CCI Paris IdF](https://www.entreprises.cci-paris-idf.fr/actualites/e-commerce-et-droit-de-retractation-une-nouvelle-obligation-pour-les-professionnels) ;
[3] [Commission européenne, FAQ article 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act),
[Bundesnetzagentur](https://bundesnetzagentur.de/EN/Areas/Digitalisation/AI/04_Transparency/guidelines/start.html) ;
[4] [Le Coin des entrepreneurs](https://www.lecoindesentrepreneurs.fr/note-de-prestation-de-service-client-particulier/) ;
[Stripe, CGV dans Checkout](https://docs.stripe.com/payments/checkout/customization/policies).

## 4. Repli de M1, décidé d'avance

Si la porte M1 échoue (identité au pixel ou plus de 30 s sur le téléphone de référence), Grégory accepte
l'encre livrée par le service (pitch §3 « Les portes » ; no-go 1 levé). À la porte R, avant M6 :

1. **ADR-0014** remplace ADR-0009 : le service compose les images d'étape avec le moteur natif.
   **Question à trancher alors** : où vivent ces images, qui contiennent l'encre de la case ? Garder les
   images deux ans contredit « la case ne reste pas sur le service » (technical.md §1.2). Deux voies : les
   produire à la livraison et les garder avec l'analyse, en le disant dans la politique de
   confidentialité ; ou les envoyer une seule fois en PDF par e-mail, puis les supprimer.
2. **Exigences [recomposition]** (REQ-50, REQ-51, REQ-52, REQ-55 à REQ-58) réécrites par Grégory ; REQ-59
   et REQ-82 reconsidérés (l'empreinte et la case gardée sur l'appareil perdent leur raison d'être).
3. **Lignes remplacées** :
   - M6.10 (empreinte) et M7.7 (seuil) : retirées si REQ-59 tombe.
   - M7.6 devient `feat: render the steps on the service and deliver them` : images composées par le
     moteur natif au contrôle, servies à la page livrée selon le point 1 ; une étape par écran, impression,
     mention IA inchangées.
   - M7.8 (case redonnée) : retirée.
   - M3.8 (Pyodide en CI) et les tests `tests/navigateur` : gardés tant que les lignes M3 restent en
     place ; leur retrait est une décision de Grégory, jamais une suppression silencieuse de tests.
4. Le reste du plan ne change pas.

Les portes M2 et M3 n'ont pas de repli : un échec ajoute des lignes de correction avant le jalon suivant
(pitch §2 « Exception » ; §3 « Les portes »).

## 5. Ce qui reste sur le poste de Grégory

Aucune case protégée n'entre dans le dépôt (technical.md §1.2, §5.1). M3.11 (Itachi), M4.9 (Itachi,
Goku, deux cases nouvelles) et M5.8 (cinq cases) tournent sur le poste. Seuls les chiffres entrent dans
les notes, et chacune de ces lignes vérifie qu'aucune image n'a été ajoutée. Pour rejouer Itachi, le test
d'identité de M3.9 accepte une case et une analyse locales en option de pytest.

## 6. Aucun appel réel dans les tests

Le modèle (M5.2 à M5.6, M7.1), Stripe (M6.13, M6.14, M7.x), le service d'e-mail (M6.15 et suivantes),
le transport SSH (M7.4) et l'horloge sont des adaptateurs remplacés par des faux de services tiers. Les
webhooks sont des charges d'exemple de Stripe, signées dans le test. Les appels réels sont tous des
lignes humaines : M5.8, M6.9 et M6.19 (service déployé, Stripe en test, modèle simulé), M8.1, M8.2.

## 7. Parallélisme

Seules les démarches humaines du §2 portent `dependsOn` et `touches`. Les lignes de code restent en
série : elles touchent les mêmes modules (`moteur`, `service`, `site/`), et la vraie limite est
l'attention de Grégory (technical.md §1.1, rang 3). Deux exceptions possibles, si Grégory veut des
voies parallèles : M6.5 (`commande`, pur) et M6.10 (`empreinte`, pur) touchent des modules disjoints.

## 8. Risques

- **Identité au pixel (M3)** : OpenCV et FreeType différents entre le poste et Pyodide. M3.4 aligne les
  versions ; la porte M1 tranche, avec son repli.
- **Mémoire et temps sur téléphone** pour une case de 4 000 px (H26) : on ne le connaît qu'en M3.11.
- **Taille de M3** : douze lignes en une semaine, dont deux refactorisations du code hérité. Si la
  semaine glisse, M4 recule ; rien ne se fait en parallèle du moteur.
- **Budget d'API** : M5.8 (5 analyses) et M8.2 (3) consomment les ~35 € ; la limite de dépense de M5.7
  les borne.
- **SIRET tardif** : M6.16 bloque seulement M6.17 et M8.2. Tout le reste se construit en mode test.
