# ADR-0004 — Outillage Python : Python 3.14, uv, Ruff, mypy strict, pytest

- **Status**: Accepted (source : conversation 2026-11-30)
- **Date**: 2026-11-30
- **Sources**: ADR-0003 ; `docs/specs/technical.md` §1 et §5 ; versions relevées le 2026-11-30 (liens ci-dessous).

## Context

ADR-0003 choisit Python. Il faut un environnement reproductible (le moteur figé doit se relancer à
l'identique en semaine 5), un format et un lint, un contrôle de types qui serve de porte au harnais, un
lanceur de tests, et un outil de bout en bout pour la fausse porte. Attributs classés (source : conversation 2026-11-30) :
exactitude, coût de réalisation, maintenabilité, réversibilité.

Versions observées le 2026-11-30 :

- Python 3.15.0 est sorti le 2026-10-09 ; 3.14 est sorti le 2025-10-07
  (https://python.org/downloads/release/python-3150/ ; https://blog.python.org/2025).
- uv 0.13.6, 2026-10-26 (https://newreleases.io/project/github/astral-sh/uv/release/0.13.6).
- Ruff 0.16.x, 2026-08 ; 0.17.0 en préparation (https://github.com/astral-sh/ruff/releases).
- mypy 2.3, 2026-07-13 (https://mypy-lang.org/). Pyrefly stable 1.0 depuis mai 2026
  (https://pyrefly.org/blog/v1.1/). ty encore en bêta, versions 0.0.x, changements cassants possibles
  entre deux versions (https://pypi.org/project/ty/0.0.70/).
- pytest 9.2.0, 2026-10-27 (https://newreleases.io/project/pypi/pytest/release/9.2.0) ;
  pytest-playwright 0.9.0, 2026-08-10 ; playwright 1.62.0, 2026-07-31 (https://www.piwheels.org/project/pytest-playwright/ ;
  https://www.piwheels.org/project/playwright/).
- opencv-python-headless 4.13.0.92, 2026-02-05 (https://pepy.tech/projects/opencv-python-headless) ;
  une ligne opencv-python 5.0 existe depuis 2026-07 (https://simple-repository.app.cern.ch/project/opencv_python).
- Pyodide suit la ligne 3.14 (uv ajoute « Pyodide 314.0.7 », https://codeberg.org/astrelion/gitmirror/issues/23).

## Decision

- **Python 3.14**, épinglé par `.python-version`.
- **uv** pour l'environnement, les dépendances et le verrou `uv.lock` ; `pyproject.toml` décrit le paquet
  `pas_a_pas` et ses points d'entrée.
- **Ruff** pour le lint et le format.
- **mypy en mode strict** comme contrôle de types bloquant ; le moteur et les outils hérités du test
  Itachi en sont exemptés par un réglage par module jusqu'à leur typage (source : conversation 2026-11-30).
- **pytest** pour tous les tests ; **pytest-playwright** pour la fausse porte.
- Dépendances d'exécution : NumPy, SciPy, Pillow, opencv-python-headless (la variante sans interface
  graphique), aux versions résolues par uv au moment de l'adoption, puis gelées par `uv.lock`.
- Commandes proposées pour `harness.config.json` :
  - `check` : `uv run --frozen ruff format --check . && uv run --frozen ruff check . && uv run --frozen mypy && uv run --frozen pytest`
  - `precommit` : `uv run --frozen ruff format --check . && uv run --frozen ruff check .`

## Options rejected

- **Python 3.15** : roues de SciPy et d'OpenCV pour 3.15 non vérifiées ; Pyodide suit 3.14.
- **pip + venv + requirements.txt** : pas de verrou transitif natif ni d'épinglage de Python.
- **Pyrefly** : stable et rapide, mais plus jeune que mypy ; à exactitude égale, l'outil le plus établi
  pour une porte bloquante.
- **ty** : en bêta, diagnostics qui peuvent changer d'une version à l'autre, impropre à une porte.
- **Playwright en TypeScript pour la fausse porte** : réintroduirait Node et un second lanceur de tests
  (ADR-0003), pour une API équivalente.

## Consequences

- Plus simple : une commande (`uv sync`) installe tout à l'identique ; le moteur figé se relance avec
  le même verrou.
- Plus difficile : les navigateurs de Playwright s'installent à part (`playwright install`), en local et
  en CI.

## Revisit if

Les roues de SciPy et d'OpenCV sont publiées pour 3.15 et Pyodide passe à 3.15 ; ty sort en version
stable ; mypy bloque sur un idiome de NumPy que Pyrefly accepte.
