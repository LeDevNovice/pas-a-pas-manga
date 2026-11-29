# Registre des hypothèses — état consolidé au 2026-11-28

Types : D = désirabilité · U = utilisabilité · F = faisabilité · V = viabilité · É = éthique/légal. Le détail et les preuves sont dans `01-probleme.md` (formulations d'origine) et `02-recherche.md` (recherches 1 à 5).

| # | Hypothèse (résumée) | Type | Statut | Preuve principale |
|---|---|---|---|---|
| H1 | D'autres amateurs ratent leurs copies de manga à la construction (proportions, placement). | D | **Ouverte** | Seul cas : Grégory. Psychologie du dessin cohérente : les non-artistes font des erreurs systématiques de placement du visage (02 §R2). Aucun entretien fait. |
| H2 | Ils veulent un pas-à-pas pour *leur* case plutôt que les tutos existants. | D | **Ouverte, nuancée** | Des tutos existent pour les personnages populaires, mais dans une pose type (02 §R1). Au moins 8 applis « photo → tuto » existent, ce qui montre une offre, pas une demande. |
| H3 | La construction automatique colle à la case. | F | **Partiellement confirmée** | Une IA qui voit la case et mesure en boucle : 0,34 cm d'erreur moyenne, 11 repères sur 11 sous 1 cm (1 cas). Détecteurs de pose du commerce : 4,5 à 6 cm. IA en un seul regard : 1,7 cm (02 §R5). |
| H4 | Des étapes fidèles à la case, sans inventer de traits. | F | **Confirmée par conception** | Les étapes 8 à 13 sont tirées des couches de l'image elle-même ; la recomposition redonne l'original moins le texte (test-goku). |
| H5 | Avec ce pas-à-pas, Grégory termine une case qu'il aurait ratée. | U | **Ouverte** | Pas-à-pas Goku produit ; dessin non réalisé. |
| H6 | L'utilisateur sait vérifier sa feuille à chaque étape. | U | **Ouverte** | — |
| H7 | Il existe une manière reconnue d'enseigner la copie pas à pas. | U | **En partie confirmée** | Pas de méthode unique, mais un noyau commun : du global au local, échafaudage avant contour, ancrage, rapports simples, vérification (02 §R2). |
| H8 | Le coût par case est compatible avec un prix acceptable. | V | **Confirmée pour l'architecture locale** (~0 $) ; **nuancée** pour une IA en ligne qui mesure en boucle (~0,05-0,25 $ par case, estimation) | 02 §R4, §R5 |
| H9 / H14 | Analyser des cases protégées est acceptable juridiquement si l'image reste sur le téléphone et qu'aucune case n'est redistribuée. | É | **Ouverte, à valider par un avocat** | VCAST, 自炊代行, Infopaq, règles des stores (02 §R3) |
| H10 | Aucune appli ne fait déjà ça assez bien. | D | **Partiellement infirmée** (l'idée générale existe) ; le créneau « case de manga + construction fidèle » n'a pas été testé en main | 02 §R1 |
| H11 | Grégory peut construire la V1 seul dans l'appétit. | F | **Plausible**, si le placement des repères est manuel (H17) | Vision classique + calcul géométrique, à sa portée (02 §R4-R5) |
| H12 | Une couche 2D de justesse calculée suffit pour des proportions justes. | F/U | **Calcul confirmé** ; le placement des repères reste à résoudre (→ H17) | test-goku, 02 §R5 |
| H13 | Les points de contrôle comptent autant que les étapes. | U | **Ouverte** | Appuyée par la théorie, non testée |
| H15 | IA de vision compatible avec un public mineur et sans conservation des données. | F/É | **Précisée** : Gemini API exclu ; Anthropic accepte les mineurs avec des garde-fous, mais conserverait 30 jours ; OpenAI conserve 30 jours, la conservation zéro est sur accord | 02 §R3, §R4 |
| H16 | Une IA sans l'image fait une bonne construction. | F | **Infirmée** (2,1 cm en moyenne, jusqu'à 7,5 cm) | 02 §R5 |
| H17 | L'utilisateur accepte de poser ~10 repères (30 à 60 s) et les place assez justement. | U/F | **Ouverte, prioritaire** | Non testée |
