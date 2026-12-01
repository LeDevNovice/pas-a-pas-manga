"""Table des tarifs du script de coût (technical.md §4.2).

Tarifs en dollars US par million de tokens, par identifiant de modèle. La table s'enrichit,
sources à l'appui, des identifiants rencontrés dans les vraies analyses.
"""

import datetime
from collections.abc import Mapping
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Tarif:
    """Les cinq tarifs d'un modèle, un par catégorie de tokens, en $ par million de tokens."""

    entree: Decimal
    sortie: Decimal
    lecture_cache: Decimal
    ecriture_cache_5m: Decimal
    ecriture_cache_1h: Decimal


@dataclass(frozen=True)
class TableTarifs:
    """Les tarifs par identifiant de modèle, avec leur date et leur source."""

    date: datetime.date
    source: str
    tarifs: Mapping[str, Tarif]


TABLE_TARIFS = TableTarifs(
    date=datetime.date(2026, 11, 30),
    source="https://platform.claude.com/docs/en/about-claude/pricing",
    tarifs={
        "claude-opus-5-5": Tarif(
            entree=Decimal("4"),
            sortie=Decimal("20"),
            lecture_cache=Decimal("0.20"),
            ecriture_cache_5m=Decimal("5"),
            ecriture_cache_1h=Decimal("8"),
        ),
    },
)
