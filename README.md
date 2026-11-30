# Pas-à-pas manga

Une appli qui transforme une case de manga choisie par l'utilisateur en pas-à-pas fidèle pour la redessiner au crayon, de la construction aux aplats.

Built by coding agents, one reviewed commit per plan line, inside a deterministic harness.

- Human guide to the harness: `docs/harness/README.md`
- Agent instructions: `AGENTS.md`
- Where the work stands: `node scripts/harness/status.mjs`
- Definition of done: `node scripts/harness/verify.mjs`
- Requirements: Node ≥ 22 (`.nvmrc`) for the harness, uv for Python (`.python-version`); `uv sync`
- Specifications: `docs/specs/`, `docs/requirements.md`, decisions: `docs/adr/`, vocabulary: `CONTEXT.md`
