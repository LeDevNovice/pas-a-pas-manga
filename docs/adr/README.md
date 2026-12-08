# Architecture decision records (human-owned)

Short MADR form. An accepted decision is never rewritten: a new one supersedes it and says so, and
the old one's status is updated. The agent proposes a decision in its report; the human writes it.

| ADR | Decision | Status |
| --- | --- | --- |
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted |
| [0002](0002-agent-harness.md) | Build with coding agents inside a deterministic harness | Accepted |
| [0003](0003-python-pour-le-moteur-et-les-scripts.md) | Python pour le moteur et les scripts, retrait du profil TypeScript | Accepted |
| [0004](0004-outillage-python.md) | Python 3.14, uv, Ruff, mypy strict, pytest | Accepted |
| [0005](0005-fausse-porte-statique.md) | Fausse porte statique sans étape de construction, sur GitHub Pages | Accepted — Superseded by ADR-0008 à l'ouverture |
| [0006](0006-mesure-d-audience-goatcounter.md) | Mesure d'audience GoatCounter, canal par paramètre d'URL | Accepted |
| [0007](0007-service-de-formulaire.md) | Service de formulaire de la fausse porte : Forminit, à revérifier en A2 | Accepted |
| [0008](0008-pages-de-vente-et-page-livree-statiques.md) | Pages de vente, de commande et livrée statiques, servies par le service sur le nom de domaine | Proposed |
| [0009](0009-recomposition-pyodide.md) | Recomposition dans le navigateur avec Pyodide et le moteur Python | Superseded by ADR-0014 |
| [0010](0010-service-une-instance-python.md) | Service : une petite instance à Paris, un processus Python, SQLite, case en mémoire | Proposed |
| [0011](0011-boucle-d-analyse-api-messages.md) | Boucle d'analyse écrite à la main sur l'API Messages, SDK `anthropic` | Proposed |
| [0012](0012-paiement-stripe-checkout.md) | Paiement : Stripe Checkout en direct, renoncement recueilli sur notre page | Proposed |
| [0013](0013-e-mail-transactionnel.md) | E-mail transactionnel : Scaleway Transactional Email | Proposed |
| [0014](0014-encre-composee-par-le-service.md) | Encre des étapes composée par le service, images gardées 30 jours | Proposed |
