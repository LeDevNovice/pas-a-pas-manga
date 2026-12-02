# ADR-0005 — Fausse porte : page statique sans étape de construction, sur GitHub Pages

- **Status**: Accepted (source : conversation 2026-11-30) — Superseded by ADR-0008 à l'ouverture de la page de vente (proposé le 2026-12-02)
- **Date**: 2026-11-30
- **Sources**: `docs/cadrage/03-pitch.md` §3 « La fausse porte » et §5 ; `docs/specs/product.md` §3.3 ;
  REQ-20 à REQ-35.

## Context

Le pitch impose une page statique, hébergée gratuitement sur GitHub Pages, sans serveur ni paiement,
faite en 3 h (C1). Elle doit révéler l'aveu au clic, lire le canal du lien de suivi, valider le
formulaire et afficher la réussite ou l'échec de l'envoi au service de formulaire. Attributs classés
(source : conversation 2026-11-30) : exactitude, coût de réalisation, maintenabilité, réversibilité.

## Decision

Un dossier `site/` : `index.html`, une feuille de style, un script JavaScript sans dépendance de
quelques dizaines de lignes, les étapes extraites de l'exemple et son crédit. Le HTML porte la validation native
(`required`, `type="email"`) ; le script lit `ref` dans l'URL, remplit le champ caché du canal, envoie
l'inscription avec `fetch` et affiche la confirmation ou l'échec. Publication par GitHub Pages depuis
`site/`, par un workflow ajouté et déclenché par Grégory.

## Options rejected

- **Générateur de site (Astro, Vite) ou React** : une étape de construction et des dépendances npm pour
  une page, contre ADR-0003.
- **HTML pur, sans JavaScript, formulaire posté directement au service** : plus simple, mais ne sait ni
  joindre le canal (REQ-27) ni afficher l'échec sur la page (REQ-35).
- **Publier depuis `docs/` sur la branche principale** : `docs/` contient les specs et le cadrage, qui
  ne doivent pas être servis.

## Consequences

- Plus simple : rien à construire, la page s'ouvre telle quelle en local et dans les tests.
- Plus difficile : le texte, le style et les états de la page n'ont pas de composant réutilisable ;
  acceptable pour une page jetable.

## Revisit if

La ligne 8 du tableau de décision ouvre un service avec une vraie page de commande (appétit 2).
