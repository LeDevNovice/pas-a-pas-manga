# ADR-0014 — Encre des étapes composée par le service, images gardées 30 jours

- **Status**: Proposed (2026-12-08) — remplace ADR-0009
- **Date**: 2026-12-08
- **Sources**: `docs/plan/checkpoints/R.md` (porte M1 échouée, décisions de Grégory du 2026-12-08, §7) ;
  `docs/cadrage/appetit-2/03-pitch.md` §3 « Les portes », M1 « Sinon : repli décidé d'avance : encre
  livrée par le serveur, risque accepté » ; `docs/plan/proposals/2026-12-02/appetit-2/plan.md` §4
  « Repli de M1 » ; `docs/cadrage/appetit-2/02-recherche.md`, droit d'auteur (Wizzgo, VCAST) ;
  technical.md §1.1 (rang 4) et §1.2 ; mesures de l'agent du 2026-12-08 (profil, mémoire) ; tarif
  DEV1-S, environ 6,55 € par mois : https://www.scaleway.com/fr/tarifs/virtual-instances/ (relevé le
  2026-12-08, à revérifier).

## Context

ADR-0009 faisait composer l'encre des étapes dans le navigateur de l'acheteur, avec Pyodide, pour
réduire le risque juridique : c'est l'acheteur qui copie, chez lui. La porte M1 a tenu l'identité au
pixel (synthétique, exemple, Itachi) mais pas le temps : 192 s environ sur le vivo Y33s pour une case de
4 000 px, contre 30 s au plus (M3.11). Le profil montre que le coût est celui du moteur lui-même (images
pleine taille à chaque étape), pas celui de Pyodide ; le correctif simple n'a rien gagné. Le repli décidé
d'avance s'applique : le service livre l'encre.

Une image d'étape contient l'encre de la case : c'est une reproduction. La garder longtemps sur le service
contredit l'esprit de « la case ne reste pas sur le service » (technical.md §1.2) et accroît l'exposition
juridique, que la recherche juge élevée pour une encre livrée par un tiers payé.

Attributs classés : exactitude, coût par analyse, coût de réalisation, risque juridique, maintenabilité.

## Decision

1. **Le service compose les images d'étape au contrôle automatique.** Le contrôle (REQ-101, REQ-102)
   appelle déjà `composer_pas_a_pas` pour compter l'encre non dessinée : le même appel rend les images.
   Le service les écrit en JPEG (qualité 82, comme `construire.py`) dans un dossier de la commande, sur le
   disque de l'instance, puis supprime la case comme avant (REQ-110, REQ-111). Une commande en relecture a
   donc déjà ses images, que la relecture montre.
2. **La page livrée affiche ces images**, servies par le service sous le lien de la commande
   (`/c/<jeton>/…`, jeton de 128 bits) : aucune autre route ne les sert.
3. **Les images sont supprimées 30 jours après la livraison**, ou au remboursement. L'analyse, elle, reste
   deux ans (REQ-126). Le dossier des images est exclu des sauvegardes. La politique de confidentialité, la
   page livrée et l'e-mail « prêt » donnent la date de suppression.
4. **Instance** : composer une case de 4 000 px demande 1,4 Go de mémoire au maximum (mesure du
   2026-12-08). STARDUST1-S (1 Go) ne suffit pas : DEV1-S (2 Go), comme le prévoit déjà ADR-0010
   (« à défaut »). Pas de fichier d'échange sur disque : la case y passerait (technical.md §1.2).
5. La chaîne Pyodide (`site/livree/`, `tests/navigateur`, l'étape de la CI, les versions alignées sur
   Pyodide) reste en place comme trace de M3.9 et M3.10 ; elle ne sert plus la livraison.

## Options rejected

- **Optimiser le moteur et repasser la porte** : une tentative sans gain ; atteindre ×6,4 sur le téléphone
  demanderait de composer à la résolution de sortie, une refonte qui touche l'exactitude (rang 1) et coûte
  plus (rang 3) que ce qu'elle rapporte (rang 4), sans garantie.
- **Assouplir le seuil (environ 3 min, une fois, images gardées sur l'appareil)** : seule option qui garde
  la réduction du risque juridique, mais Android suspend un onglet en arrière-plan, la mémoire d'un
  téléphone de 4 Go n'est pas connue, et toute la mécanique de la case gardée et redonnée reste à faire.
- **Mode mixte (l'appareil compose s'il est rapide, sinon le service)** : deux chemins de livraison, et le
  risque juridique existe quand même sur le second.
- **Images gardées deux ans avec l'analyse** : un stock durable de reproductions, sauvegardes comprises.
- **PDF envoyé une fois par e-mail, puis supprimé** : contraire à la page web d'une étape par écran
  (REQ-53, recherche), copie chez le prestataire d'e-mail, environ 6 Mo par envoi, aucun renvoi possible,
  et une dépendance de plus pour le PDF.

## Consequences

- Plus simple : un seul moteur, qui tourne au même endroit que le contrôle ; la page livrée n'est plus
  qu'un affichage, rapide sur tout téléphone ; l'empreinte, son seuil et la case redonnée disparaissent
  (M6.10, M7.7, M7.8 retirées), ainsi que la case gardée sur l'appareil (REQ-82).
- Plus difficile : le risque juridique monte, accepté par Grégory ; le service garde des reproductions
  30 jours ; une tâche de suppression de plus ; l'hébergement passe d'environ 3,35 € à environ 6,55 € par
  mois, au-dessus du poste « 0 à 5 € » (décision de Grégory, voir plan.md de cette proposition) ; une
  case de 4 000 px occupe le seul ouvrier une minute ou deux de plus au contrôle.

## Revisit if

Un ayant droit se manifeste ; le volume rend l'instance trop petite ; un moteur à la résolution de sortie
compose une case de 4 000 px en 30 s au plus sur le téléphone de référence, ce qui rouvrirait ADR-0009.
