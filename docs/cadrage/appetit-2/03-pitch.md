# 03 — Pitch de l'appétit 2 : vendre le pas-à-pas d'une case (v2, 2026-12-02)

Légende : `[dit]` = Grégory l'a dit (avec la date) · `[source]` = lien ou document · `[hypothèse]` = à vérifier.
Matériau : `00-capture.md`, `01-probleme.md` (énoncé validé, registre, décisions), `02-recherche.md`
(rapport sourcé). Le cadrage de l'appétit 1 (`../03-pitch.md`, `../registre.md`) reste la base.

---

## 1. Problème

**Qui** : des adultes qui aiment reproduire au crayon des cases de manga qu'ils choisissent, seuls ou avec un
enfant, et qui achètent pour eux `[dit 2026-12-02]`.

**Le problème** : pour un personnage populaire dans une pose type, un tuto gratuit existe et suffit (cas du
beau-frère et de son fils, tuto YouTube de Dragon Ball Z, `[dit 2026-12-02]`). Pour **leur** case (une scène,
une pose, plusieurs personnages, des bulles, un décor), il n'y a pas de tuto : ils recopient à l'instinct,
l'erreur de construction se voit tard, et ils abandonnent ou renoncent aux cases difficiles (énoncé de
l'appétit 1, validé le 2026-11-28 ; énoncé de l'appétit 2 validé le 2026-12-02).

**Preuves** : Grégory lui-même ; un cas où le gratuit a suffi. **Aucune preuve qu'un autre adulte paie**
(H22) ni qu'il veuille une case sans tuto (H2). Grégory a décidé de vendre sans attendre la mesure de
demande (C2 non diffusée) `[dit 2026-12-02]` : **la première preuve de demande sera la vente elle-même.**

**Ce qui change** par rapport à l'appétit 1 : le moteur convainc Grégory `[dit 2026-12-02]` (exemple noté
juste partout, Goku v2 et Itachi justes), et il veut une fidélité **entière** : autres personnages, bulles
et leur texte, décor, trames et effets `[dit 2026-12-02]`.

---

## 2. Appétit

| | Valeur |
|---|---|
| **Durée** | **8 semaines** jusqu'à une page de vente **ouverte, conforme et testée** (une commande payée par un proche en recette), puis **4 semaines d'observation** `[dit 2026-12-02]` |
| **Exception** | Pas d'ouverture sans la fidélité entière : si M2 échoue, on corrige le moteur d'abord, **quitte à dépasser les 8 semaines** `[dit 2026-12-02]` |
| **Travail** | Développement guidé par IA, en arrière-plan en semaine et le week-end `[dit 2026-12-02]`. La vraie limite est **l'attention de Grégory** `[hypothèse]` |
| **Argent** | **100 € au plus avant la première vente, sans avocat** `[dit 2026-12-02]` |
| **Public** | Seul un adulte commande et paie ; aucune donnée d'enfant `[dit 2026-12-02]` |
| **Preuve de demande (H22)** | Au moins **une commande d'un inconnu** pendant les 4 semaines d'observation. Une commande d'un proche ne compte pas `[dit 2026-12-02]` |

### Où tournent les analyses `[dit 2026-12-02]`

- **M1 et M2** (recomposition et fidélité entière) : dans le Claude Code de Grégory, sur son abonnement Pro,
  sur des cases de **ses propres volumes**, pour son étude, comme à l'appétit 1. Hors des 100 €.
- **L'API** ne sert qu'à **M3** (le coût réel de la boucle écrite sur l'API) et à la **recette** : environ
  **8 analyses**, dans le budget.

### Le budget de 100 €, poste par poste `[source : 02-recherche.md]`

| Poste | Montant |
|---|---|
| Micro-entreprise (guichet unique) | 0 € |
| Médiateur de la consommation, 3 ans | ≤ 50 € |
| Nom de domaine, 1 an | ~10 € |
| Hébergement (quotas gratuits) | 0 à 5 € |
| Crédits d'API : M3 (5 cases) + recette (3) | ~35 €, soit ~8 analyses à ≤ 4,5 $ |

---

## 3. Solution, à gros traits

### Le principe : le serveur renvoie des données, l'acheteur compose son encre `[dit 2026-12-02]`

Le moteur fonctionne déjà en deux temps (`../test-aveugle-itachi/SCHEMA.md`) : l'IA produit des **données
grossières** (polygones des personnages, des masses et des parties, repères, contrôles, ordre des étapes),
puis le moteur attribue **au pixel** l'encre de l'image à ces zones. L'appétit 2 coupe le chemin à cet
endroit :

1. **Le serveur** reçoit la case, la fait analyser (boucle d'agent sur l'API, Opus 5.5), l'oublie, et ne garde
   que l'analyse (JSON).
2. **La page livrée** fait tourner **le même moteur** (Python dans le navigateur, Pyodide) sur **l'image que
   l'acheteur a gardée** et affiche les écrans, de la construction jusqu'à toute la case encrée. Elle
   s'imprime depuis le navigateur.
3. **Sur un autre appareil**, l'acheteur redonne sa case : la page la ramène aux dimensions analysées et la
   compare par empreinte perceptive (tolérante à une recompression). Si elle ne correspond pas, un message
   l'explique et propose le remboursement par e-mail.

Pourquoi : livrer l'encre depuis le serveur est très probablement une reproduction faite par un tiers payé
(Wizzgo 2008, VCAST 2017). Recomposée chez l'acheteur, c'est lui qui copie, chez lui. C'est **la réduction de
risque préférée, pas une condition** : si elle s'avère infaisable (M1), Grégory accepte le risque de l'encre
livrée par le serveur, en connaissance de cause `[dit 2026-12-02]` (interprétation, pas un avis d'avocat).

### L'offre

- **Un service web « fait pour vous », à l'unité : 9,99 €, prix unique** `[dit 2026-12-02]`. Pas
  d'abonnement, de prix libre ni de case gratuite ; l'exemple Pepper&Carrot complet sert d'aperçu.
- **Plafond de coût par analyse** (tokens et tours bornés) : une analyse qui l'atteint s'arrête et la
  commande est remboursée.
- **Paiement** : Stripe Checkout en direct (~0,40 €).
- **Livraison** : « en quelques minutes, au plus 24 h ». **Les 20 premières commandes sont relues par
  Grégory avant d'être livrées** (le délai de 24 h le permet) ; ensuite, le contrôle automatique seul.
- **Contrôle automatique** avant toute livraison : schéma d'analyse valide, et le moteur vérifie 100 % de
  l'encre couverte et 0 pixel ajouté. Un échec, un refus du modèle ou un délai dépassé : remboursé, jamais de
  reformulation pour contourner un refus.

### L'économie d'une vente à 9,99 € `[source : 02-recherche.md]`

| | Montant |
|---|---|
| Prix (franchise de TVA) | 9,99 € |
| Stripe | −0,40 € |
| Cotisations (21,2 % en BIC) | −2,12 € |
| API au seuil de 4,5 $ (~4,2 €) | −4,20 € |
| **Reste** | **~3,30 €**, moins les échecs remboursés (API et frais Stripe perdus) |

Équilibre à environ 6,7 $ par analyse avec 10 % d'échecs. Au-dessus de 4,5 $ médians, on réduit le coût
avant d'ouvrir ; le prix ne bouge pas.

### Le parcours de l'acheteur

1. Page de vente : la promesse, l'exemple complet, le prix, « Commander ».
2. Il dépose sa case (gardée dans son navigateur), atteste source licite, usage privé et majorité.
3. Il coche la case **non pré-cochée** d'exécution immédiate et de renoncement à la rétractation, et paie.
4. L'analyse tourne ; écran d'avancement ; e-mail de confirmation (support durable) avec le lien.
5. Il ouvre la page : son pas-à-pas, toute la case comprise, se compose sur son appareil.

### Le calendrier

| Semaines | Travail | Porte |
|---|---|---|
| **1** | **M1** : le moteur dans un navigateur (Pyodide) sur Itachi, rejoué depuis le JSON existant ; écrans identiques au pixel près ; temps sur un téléphone moyen et sur une image de 4000 px. **En parallèle (démarches)** : déclaration de la micro-entreprise le premier jour (SIRET, 1 à 4 semaines), compte Stripe en test. | M1 |
| **2-3** | **M2** : la fidélité entière (autres personnages, bulles et texte, décor, trames ; prétraitement Python), sur le Pro de Grégory, sur Itachi complet, Goku avec bulles **et 2 cases nouvelles** de ses volumes ; grille de notation par case. | M2 |
| **4** | **M3** : la boucle d'agent écrite sur l'API, avec cache et effort réduit ; coût mesuré tour par tour sur 5 cases. Choix et souscription du médiateur dès le SIRET. | M3 |
| **5-6** | Le service : dépôt, paiement Stripe, file d'analyse, page qui compose dans le navigateur, e-mails, remboursement automatique, relecture des 20 premières commandes. **Conformité étalée sur ces deux semaines** : CGV et mentions (modèles DGCCRF/CCI), bouton « Se rétracter du contrat ici », confidentialité (Anthropic, États-Unis, clauses types), registre CNIL, suppression de l'image après analyse, mention IA et métadonnée (AI Act art. 50), adresse de retrait. | |
| **7** | Recette : 3 analyses réelles sur l'API, une commande payée par un proche, corrections. | |
| **8** | Ouverture sur le nom de domaine ; annonce à l'audience de Grégory. | **Page ouverte et conforme** |
| **9-12** | Observation : commandes, échecs, délais, coûts réels. | **≥ 1 commande d'un inconnu** |

### Les portes

| Mesure | Réussie si | Sinon |
|---|---|---|
| **M1** recomposition (fin S1) | Écrans identiques au pixel près, composition en ≤ 30 s sur un téléphone moyen `[hypothèse : seuil]` | Repli décidé d'avance : encre livrée par le serveur, risque accepté `[dit 2026-12-02]` |
| **M2** fidélité entière (fin S3) | Sur les 4 cases : 100 % de l'encre, 0 pixel ajouté, étapes justes à la grille | **On corrige le moteur avant tout le reste**, quitte à dépasser 8 semaines `[dit 2026-12-02]` |
| **M3** coût (fin S4) | Médiane ≤ 4,5 $ sur 5 cases, aucun refus | Au-dessus : réduire le coût avant d'ouvrir. Un refus : arrêt et décision de Grégory |

---

## 4. Pièges

| # | Piège | Comment on l'évite |
|---|---|---|
| 1 | **Le SIRET tarde** et bloque Stripe en mode réel. | Déclaration le premier jour ; tout se construit en mode test ; il reste 7 semaines de marge. |
| 2 | **Le budget d'API s'épuise.** | M1 et M2 sur le Pro (hors budget) ; ~8 analyses API seulement ; plafond par analyse. |
| 3 | **8 analyses ne mesurent pas un taux de refus.** | Assumé : on détecte, on ne prouve pas. En production, chaque refus est remboursé et compté ; au-delà de 1 refus sur 10 commandes, Grégory décide. |
| 4 | **M2 dérape** (fidélité entière plus dure que prévu). | Choisi : on corrige d'abord, l'ouverture recule `[dit 2026-12-02]`. |
| 5 | **La fidélité entière fait exploser les tours** (Itachi : 161 appels d'outils). | Prétraitement Python, cache, effort réduit ; M3 tranche ; plafond par analyse. |
| 6 | **L'acheteur redonne une case recompressée.** | Mise aux dimensions analysées et empreinte perceptive ; sinon remboursement proposé. |
| 7 | **L'attention de Grégory** ne suffit pas. | Une ligne de plan par session ; conformité sur modèles ; relecture limitée aux 20 premières commandes. |
| 8 | **Personne n'achète.** | Assumé `[dit 2026-12-02]` ; 4 semaines d'observation ; un proche ne compte pas. |

---

## 5. No-gos de l'appétit 2

| # | No-go | Condition qui le ferait revenir |
|---|---|---|
| 1 | Livrer l'encre de la case depuis le serveur | M1 échoue (repli décidé d'avance) |
| 2 | Ouvrir sans la fidélité entière | — `[dit 2026-12-02]` |
| 3 | Prix modulé, abonnement, packs, prix libre, case gratuite | Des acheteurs qui reviennent (packs) |
| 4 | Kit dans l'IA de l'acheteur, appli native, Etsy, Gumroad, Fiverr | Une demande explicite ; la fin de la règle Etsy |
| 5 | Avocat, RC Pro avec option PI | Des revenus réels, ou une mise en demeure |
| 6 | Nom de série ou case protégée dans la page, le référencement ou les messages (H24) | Une licence |
| 7 | Batch API et Files API pour l'analyse | — |
| 8 | Ventes aux mineurs, couleur, vidéo | Une demande explicite des acheteurs |
| 9 | Diffusion C2 de la fausse porte | — |

## 6. Ce que la v2 corrige (critique du 2026-12-02)

- **B1 budget** : M1 et M2 sur le Pro ; l'API pour M3 et la recette seulement (~8 analyses).
- **B2 prix** : prix unique 9,99 €, plafond de coût par analyse.
- **B3 marge** : cotisations comptées (~3,30 € restants au seuil).
- **B4 repli de M2** : supprimé ; on corrige d'abord.
- **B5 repli de M1** : gardé et assumé ; la recomposition est la réduction de risque préférée, pas une condition.
- **B6, C3 fin** : page ouverte en 8 semaines, puis 4 semaines ; seule une commande d'un inconnu prouve H22.
- **A2 contrôle** : défini ; 20 premières commandes relues ; M2 sur 4 cases dont 2 nouvelles.
- **A4** : M1 aussi sur une image de 4000 px. **A7** : empreinte perceptive et remboursement.
- **C1** : M1, M2 et M3 en série. **C4** : conformité sur deux semaines.
- **Acceptés comme risques** : A3/B7 (refus seulement détecté), A5 (copie transitoire chez Anthropic, données dérivées), A6 (demande non prouvée avant l'ouverture).

---

## Rapport du critique (2026-12-02, contexte neuf, tel quel)

Verdict : **REFAÇONNER.** Constats principaux, dans les mots du critique :

- A1 Coût (H19) : « ~2 $ par analyse » n'est pas prouvé ; ~9 $ estimés sur Itachi pour un seul personnage, 161 appels d'outils ; la fidélité entière ajoute du contenu.
- A2 Fidélité entière (H33) jugée sur 3 cases choisies par Grégory ; M2 n'en teste que 2 ; le « contrôle automatique » qui garde la livraison n'est pas défini.
- A3 Refus (H21) : 1 essai par modèle ; le registre prévoit 20 analyses, le pitch en finance ~15 pour tout.
- A4 M1 mesurée sur Itachi seul ; seuil de 30 s supposé ; image de 4000 px sur téléphone d'entrée de gamme non couverte.
- A5 Droit : le serveur reçoit l'image entière et l'envoie aux États-Unis ; les données renvoyées dérivent de l'œuvre ; H24 sans réponse.
- A6 Demande (H22) et attente (H28) sans preuve ; le seul cas connu va contre (le gratuit a suffi).
- A7 Empreinte : une case recompressée par messagerie fait refuser la composition à un acheteur qui a payé et renoncé à la rétractation ; rien n'est prévu.
- B1 Budget faux : ~38 $ restants = ~8 analyses à 4,5 $, alors que M2, M3, la recette et la commande test en demandent 13 à 18 (58 à 160 $).
- B2 Prix modulé inapplicable : on paie avant l'analyse, qui seule révèle le coût.
- B3 Marge surestimée : cotisations (~2 €) non comptées ; il reste ~3 € au seuil de 4,5 $, moins les échecs remboursés.
- B4 Le repli de M2 (personnage seul) retire la valeur de l'appétit sans réduire le risque.
- B5 Le repli de M1 accepte le risque qui justifie toute l'architecture de recomposition.
- B6 Une commande du beau-frère satisfait le critère de fin sans prouver H22.
- B7 H21 : 20 analyses au registre, ~15 au pitch pour tout, sans le dire.
- C1 Semaines 1-2 surchargées ; M3 dépend de M2, donc pas en parallèle.
- C2 SIRET + Stripe réel + médiateur sur le chemin critique de la semaine 7.
- C3 « Une commande encaissée en semaine 8 » dépend d'un inconnu : un pari, pas une limite.
- C4 Conformité en une seule semaine.

Recommandations du critique : refaire le budget d'API depuis le coût réel ; semaines 1-2 = M1 puis M2, M3 ensuite ; prix unique ; exiger une commande d'un inconnu ; décider si l'appétit garde un sens sans la fidélité entière.
