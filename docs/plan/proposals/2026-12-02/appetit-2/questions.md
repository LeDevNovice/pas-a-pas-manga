# Questions ouvertes — specs de l'appétit 2 (proposition du 2026-12-02)

Matériau : `docs/cadrage/appetit-2/` (pitch v2 `03-pitch.md`, décisions `01-probleme.md`, recherche
`02-recherche.md`), les specs, exigences et ADR en vigueur. Le plan n'est pas touché.

## Tranché avec Grégory le 2026-12-02 (cité `conversation 2026-12-02`)

| Question | Réponse |
|---|---|
| Périmètre des specs | Tout l'appétit 2 : M1, M2, M3, le service et la conformité ; les règles qui dépendent de la recomposition sont marquées **[recomposition]**. |
| Relecture des 20 premières commandes | Par une commande locale (pas d'interface d'administration web). |
| Durée d'accès à la page livrée | Déléguée à l'agent ; l'agent propose **deux ans** après recherche, à confirmer (Q1). |
| Classement des attributs | Exactitude > coût par analyse > coût de réalisation > réduction du risque juridique > maintenabilité. |
| Image des commandes en relecture | Gardée jusqu'à la décision de relecture, 24 h au plus après le paiement, puis supprimée. Lève la tension entre « suppression dès l'analyse terminée » (recherche) et « relues avant d'être livrées » (pitch). |

## À trancher, du plus coûteux au moins coûteux en cas de mauvaise supposition

| # | Question | Proposé par défaut | Ce que ça bloque |
|---|---|---|---|
| Q2 | **Quand la case part-elle vers le service ?** Avant la redirection vers Stripe (un onglet fermé au retour ne bloque pas l'analyse, mais une case non payée reste en mémoire jusqu'à l'expiration de la session) ou au retour du paiement (rien avant de payer, mais une commande payée peut rester sans case). | Avant la redirection ; suppression à l'expiration de la session (REQ-92). | REQ-92, technical §4.11, ADR-0012 ; la politique de confidentialité. |
| Q3 | **Refus : repli vers un autre modèle ?** L'API propose un repli serveur (`fallbacks`) quand un modèle refuse. La recherche dit qu'aucun repli ne s'applique à un refus d'Opus 5.5 ; la documentation relevée le 2026-12-02 l'offre pour `claude-opus-5-5`. Envoyer la même demande à un autre modèle n'est pas une reformulation, mais va contre l'esprit de « remboursé, jamais contourné ». | Pas de repli : refus = arrêt et remboursement (REQ-75). | REQ-75, ADR-0011, le taux de refus mesuré. |
| Q4 | **Valeurs du plafond et du délai d'analyse** : budget de tâche (≥ 20 000 tokens), tours maximum, coût cumulé maximum, durée maximum. | Fixées après M3 à partir des mesures ; d'ici là, coût maximum 6,7 $ (l'équilibre du pitch) et délai 60 min, à confirmer. | REQ-74, REQ-76, CA-74, CA-76. |
| Q13 | **La fausse porte à l'ouverture** : sa page GitHub Pages renvoie-t-elle vers le nom de domaine, est-elle retirée, ou reste-t-elle telle quelle ? Et les inscrits de l'appétit 1 sont-ils prévenus (la mention RGPD promettait « prévenir de l'ouverture ») ? | Redirection vers le domaine ; prévenir les inscrits à l'ouverture, conformément à REQ-30. | ADR-0008, une ligne d'ouverture du plan. |
| Q14 | **Relecture par SSH** : la case d'une commande en relecture est copiée dans un dossier temporaire du poste de Grégory, effacé à la décision. C'est une copie de plus, à dire dans la politique de confidentialité. Autre voie : ouvrir la page livrée de la commande avec un jeton d'administration, la case restant sur le service. | Copie temporaire par SSH, effacée à la décision. | technical §2.1, REQ-111, politique de confidentialité. |
| Q12 | **Métadonnée IA (REQ-135)** : quel format (balise `meta`, IPTC `digitalSourceType`, C2PA) ? Et l'article 50 de l'AI Act vise-t-il un service qui **utilise** un modèle (déployeur) ou seulement son **fournisseur** ? La recherche l'applique au service ; c'est une lecture à vérifier. | Une balise `meta` simple et la mention visible ; à revoir si la lecture change. | REQ-135, CA-135. |
| Q11 | **Rétractation** : l'accusé de réception par e-mail (REQ-133) est une lecture de la directive (UE) 2023/2673, non sourcée dans le matériau. Et que fait le service d'une rétractation reçue après le renoncement exprès (remboursement ou réponse expliquant le renoncement) ? | Accusé de réception automatique ; la réponse au fond reste une tâche de Grégory. | REQ-132, REQ-133. |
| Q5 | **Téléphone de référence** de REQ-52 : quel modèle (le pitch dit « un téléphone moyen ») ? | Un téléphone Android de milieu de gamme de 2023-2024 que Grégory a sous la main. | REQ-52, CA-52, porte M1. |
| Q6 | **Seuil d'empreinte** : quelle distance de Hamming tolérer ? | À mesurer pendant M1 sur des recompressions JPEG (qualité 50 à 90) et des envois par messagerie, puis fixé. | REQ-57, CA-56, CA-57. |
| Q8 | **Tranchée le 2026-12-08 (Grégory) : aucune limite chiffrée, mesure en M4.9 (technical.md §4.7).** **Zones grossières** : faut-il une limite chiffrée (points par polygone, surface minimale) pour qu'un polygone ne recopie pas le trait au pixel près ? La recherche le demande sans le chiffrer. | Pas de limite chiffrée avant M2 ; la mesurer sur les analyses de M2. | REQ-64, format v2 (§4.7). |
| Q7 | **Tranchée le 2026-12-08 (Grégory) : déclaré par l'analyse ; croquis à sa place puis phases communes ; principal puis ordre de `elements` au chevauchement (technical.md §4.7).** **Ordre des étapes des éléments** : l'analyse le déclare (proposé), ou le moteur l'impose (par exemple autres personnages après le personnage principal, bulles et texte à la fin, trames et effets avant le contrôle final) ? | Déclaré par l'analyse, dans `sequence_croquis`. | REQ-63, CA-63, format v2. |
| Q9 | **Fichiers acceptés** : formats (JPEG, PNG, WebP ?), taille maximale, petit côté minimal, et sort d'une case en couleur (no-go 8 : « couleur » exclue) : refusée, ou convertie en gris avec un avertissement ? | JPEG et PNG ; taille et petit côté à fixer ; couleur convertie en gris avec un avertissement. | REQ-83, CA-83. |
| Q10 | **E-mail « prêt »** (REQ-122) en plus de l'e-mail de confirmation : le pitch ne prévoit qu'un e-mail ; avec une livraison qui peut prendre 24 h, un second paraît utile. | Oui. | REQ-122, CA-122. |
| Q1 | **Durée de conservation** (tranchée par délégation, à confirmer) : analyse et e-mail gardés **deux ans après la livraison**, puis supprimés ; pièces comptables gardées dix ans hors de la base. Raisons : la garantie légale de conformité d'un contenu numérique fourni en une fois dure deux ans (ordonnance n° 2021-1247, C. consom. L224-25-12 s. ; [INC](https://www.inc-conso.fr/content/la-garantie-legale-de-conformite-est-etendue-au-numerique), [Eurojuris](https://www.eurojuris.fr/page/categories/informatique-et-internet-6200/articles/extension-garantie-legale-conformite-aux-services-numeriques-40728.htm)) : il faut l'analyse pour remettre la page en conformité ; la CNIL recommande deux ans pour les comptes inactifs d'achat de contenus numériques ([CNIL](https://cnil.fr/fr/achat-de-contenus-numeriques-quelle-duree-de-conservation-des-comptes-inactifs)) ; commandes et facturation : dix ans au titre comptable ([CNIL, exemple de vente en ligne](https://www.cnil.fr/fr/exemple-dinformation-clients-dun-site-de-vente-en-ligne-prospection-par-courriel-et-transmission-de) ; C. com. L123-22, [LegalPlace](https://www.legalplace.fr/guides/conservation-documents-comptables/)). Écartés : un an (plus court que la garantie), 90 jours (idem), sans limite (durée à justifier au RGPD). | Deux ans. | REQ-126 à REQ-128, politique de confidentialité, registre CNIL. |
| Q15 | **Budget d'hébergement** : l'instance coûte environ 3,35 € HT par mois (relevé à revérifier) ; au-delà d'un mois et demi avant la première vente, elle dépasse le poste « 0 à 5 € ». Accepter, ou démarrer l'instance seulement à la recette (semaine 7) ? | Démarrer l'instance à la recette ; tout se teste en local avant. | ADR-0010, budget. |
| Q16 | **Textes des nouvelles pages et des e-mails** : `design.md` ne couvre que la fausse porte. Une proposition de design pour la page de vente, la page de commande, la page livrée et les e-mails est à faire avant les lignes qui les construisent (comme M1.13 l'a fait). | Une ligne de plan dédiée. | REQ-80, REQ-87, REQ-120 à REQ-124, REQ-134. |
| Q17 | **Langue** : la fausse porte est en français seulement (REQ-38) ; la page de vente aussi ? | Français seulement. | Nouvelle règle à ajouter si oui. |
| Q18 | **Facture** : en franchise de TVA, l'acheteur reçoit-il une facture (mention « TVA non applicable, art. 293 B du CGI ») ou le reçu Stripe suffit-il ? Le matériau n'en dit rien. | À vérifier sur les modèles DGCCRF et CCI lors de la rédaction des CGV. | Peut-être une règle de plus. |
| Q19 | **Redémarrage du service** : la case n'étant qu'en mémoire, un redémarrage perd les analyses en cours et les relectures en attente. Les rembourser (REQ-112), ou garder la case sur disque chiffré le temps d'une commande ? | Rembourser ; un redémarrage doit rester rare. | REQ-112, ADR-0010. |
| Q20 | **Prévenir Grégory d'une relecture** : un e-mail « commande à relire » (REQ-107), ou il consulte lui-même la liste avec la commande de relecture ? Le délai de 24 h plaide pour l'e-mail. | E-mail. | REQ-107. |
| Q21 | **Textes de l'analyse sur la page livrée** : les légendes écrites par le modèle peuvent nommer le personnage ou la série de la case de l'acheteur. La page livrée est privée ; le no-go 6 vise « la page, le référencement ou les messages ». Faut-il interdire ces noms dans les textes de l'analyse ? | Non pour la page livrée privée ; oui pour les e-mails (REQ-94). | REQ-94, consigne de la boucle d'analyse. |

## Notes pour le relecteur

- **Repli de M1** : la recherche propose « la construction seule » comme repli honnête ; le pitch v2 a
  décidé « l'encre livrée par le service, risque accepté ». Le pitch, plus récent et décidé, est suivi.
- **REQ-106** compte les commandes **relues** (livrées ou remboursées à la relecture), pas les commandes
  livrées : une commande remboursée à la relecture compte parmi les 20 (proposé).
- **REQ-13** (aucun pixel ajouté) et **REQ-16** (format décrit) de l'appétit 1 s'appliquent aussi au
  format v2 ; ils ne sont pas redoublés.
- Les versions de Pyodide, des tarifs Scaleway et des champs de Stripe ont été relevées sur des pages
  parfois tierces le 2026-12-02 ; chaque ADR dit ce qui est à revérifier.
