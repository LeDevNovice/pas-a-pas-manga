# Absent du plan de l'appétit 2 (proposition du 2026-12-02)

Ce que le plan M3 à M9 ne construit pas, délibérément, et ce qui le ferait entrer dans un plan. Les no-gos
du pitch (product.md §5.2, technical.md §7.1) restent valables et ne sont pas répétés ici.

| Absent | Condition qui le ferait entrer |
|---|---|
| Encre livrée par le service | La porte M1 échoue : lignes de remplacement de plan.md §4. |
| Lignes de correction du moteur | La porte M2 échoue : Grégory les ajoute avant M5. |
| Lignes de réduction du coût (effort, recadrages, nombre de tours) | La porte M3 donne une médiane au-dessus de 4,5 $. |
| Analyses réelles dans `commands.check` ou en CI | Aucune : elles restent des lignes humaines (technical.md §5.1). |
| Mesure automatique du temps sur téléphone (REQ-52) | Un appareil de référence joignable par la CI ; d'ici là, mesure à la main en M3.11. |
| Interface d'administration, tableau de bord des commandes, compteur de refus | La relecture locale ne suffit plus, ou plus de 10 commandes par semaine ; le bilan de M9.1 se fait à la main (base, tableau de bord de Stripe). |
| Alertes de supervision (disponibilité, file bloquée) | Une panne non vue pendant l'observation ; d'ici là, l'e-mail « commande à relire » et le remboursement à 24 h bornent le préjudice. |
| Plusieurs ouvriers d'analyse | ADR-0010 « Revisit if » : les 24 h ne tiennent plus avec un seul. |
| Réécriture du code hérité aux noms du glossaire, typage strict du moteur | Une ligne qui doit changer ce code au-delà de M3.5, M3.6 et M4.2 à M4.5. |
| Pyodide servi depuis un CDN | Choix de M3.7 (`decide`) ; proposé : servi par le service (ADR-0008). |
| Étiquette `moteur-fige-2` | Grégory la juge utile pour les notes de M4.9 ; aucune exigence ne la demande. |
| Facture distincte du reçu Stripe | Décision Q18 en M6.17. |
| Pages en anglais | Décision Q17 en M6.2. |
| Prévenir les inscrits de la fausse porte par un envoi automatisé | Aucune : action de Grégory en M8.5, depuis la console de Forminit. |
