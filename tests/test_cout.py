"""Tests du cœur de pas_a_pas.cout, sur des journaux synthétiques."""

import datetime
import json
from decimal import Decimal
from typing import Any

import pytest

from pas_a_pas.cout import ModeleInconnu, cout_estime, requetes
from pas_a_pas.cout.tarifs import TABLE_TARIFS, TableTarifs, Tarif


def ligne_assistant(
    request_id: str,
    modele: str = "claude-opus-5-5",
    entree: int = 0,
    sortie: int = 0,
    lecture_cache: int = 0,
    ecriture_cache_5m: int = 0,
    ecriture_cache_1h: int = 0,
    detail_cache: bool = True,
) -> str:
    """Une ligne `assistant` synthétique au format observé en M1.2."""
    usage: dict[str, Any] = {
        "input_tokens": entree,
        "output_tokens": sortie,
        "cache_read_input_tokens": lecture_cache,
        "cache_creation_input_tokens": ecriture_cache_5m + ecriture_cache_1h,
    }
    if detail_cache:
        usage["cache_creation"] = {
            "ephemeral_5m_input_tokens": ecriture_cache_5m,
            "ephemeral_1h_input_tokens": ecriture_cache_1h,
        }
    return json.dumps(
        {
            "type": "assistant",
            "requestId": request_id,
            "cwd": "/tmp/analyse-synthetique",
            "message": {"model": modele, "usage": usage},
        }
    )


def journal_ca_01() -> list[str]:
    return [
        ligne_assistant(
            "req_A",
            entree=50_000,
            sortie=100_000,
            lecture_cache=1_000_000,
            ecriture_cache_5m=200_000,
        )
    ]


def test_ca_01_valorise_chaque_categorie_au_tarif_du_modele() -> None:
    """REQ-04, CA-01 : 50 k entrée, 100 k sortie, 1 M lecture, 200 k écriture 5 min → 3,40 $."""
    assert cout_estime(requetes(journal_ca_01()), TABLE_TARIFS) == Decimal("3.40")


def test_ca_02_ecriture_de_cache_a_1_h_au_tarif_du_modele() -> None:
    """REQ-04, CA-02 : 100 k d'écriture de cache à 1 h → 0,80 $ ; 0,40 $ si ce tarif vaut 4 $."""
    journal = [ligne_assistant("req_A", ecriture_cache_1h=100_000)]
    autre_table = TableTarifs(
        date=TABLE_TARIFS.date,
        source=TABLE_TARIFS.source,
        tarifs={
            "claude-opus-5-5": Tarif(
                entree=Decimal("4"),
                sortie=Decimal("20"),
                lecture_cache=Decimal("0.20"),
                ecriture_cache_5m=Decimal("5"),
                ecriture_cache_1h=Decimal("4"),
            )
        },
    )
    assert cout_estime(requetes(journal), TABLE_TARIFS) == Decimal("0.80")
    assert cout_estime(requetes(journal), autre_table) == Decimal("0.40")


def test_ecriture_de_cache_non_detaillee_au_tarif_5_min() -> None:
    """REQ-04 : sans `cache_creation` détaillé, 200 k d'écriture de cache valent 1,00 $ (5 min)."""
    journal = [ligne_assistant("req_A", ecriture_cache_5m=200_000, detail_cache=False)]
    assert cout_estime(requetes(journal), TABLE_TARIFS) == Decimal("1.00")


def test_ca_03_une_requete_sur_plusieurs_lignes_comptee_une_fois() -> None:
    """REQ-03, CA-03 : req_A sur trois lignes (sortie 8, 8, 310) → une requête, 310 en sortie."""
    journal = [ligne_assistant("req_A", entree=1_000, sortie=s) for s in (8, 8, 310)]
    lues = requetes(journal)
    assert len(lues) == 1
    assert (lues[0].entree, lues[0].sortie) == (1_000, 310)


def test_deux_requetes_distinctes_comptees_chacune() -> None:
    """REQ-03 : deux requestId différents donnent deux requêtes, chacune comptée."""
    journal = [ligne_assistant("req_A", entree=1_000), ligne_assistant("req_B", entree=2_000)]
    assert [r.entree for r in requetes(journal)] == [1_000, 2_000]


def test_seules_les_lignes_assistant_sont_lues() -> None:
    """REQ-04 : les lignes qui ne sont pas `assistant` ne produisent aucune requête."""
    autres = [
        json.dumps(
            {"type": "user", "cwd": "/tmp/analyse-synthetique", "message": {"role": "user"}}
        ),
        json.dumps({"type": "system", "subtype": "exemple"}),
        json.dumps({"type": "file-history-snapshot"}),
    ]
    journal = [autres[0], *journal_ca_01(), *autres[1:]]
    assert cout_estime(requetes(journal), TABLE_TARIFS) == Decimal("3.40")


def test_ca_09_ligne_aux_compteurs_nuls_ignoree() -> None:
    """REQ-09, CA-09 : CA-01 plus une ligne `<synthetic>` à zéro → 3,40 $ sans erreur."""
    journal = [*journal_ca_01(), ligne_assistant("req_synthetique", modele="<synthetic>")]
    assert cout_estime(requetes(journal), TABLE_TARIFS) == Decimal("3.40")


def test_ca_06_modele_absent_de_la_table() -> None:
    """REQ-06, CA-06 : `claude-inconnu-9` arrête le calcul sans montant, en le nommant."""
    journal = [*journal_ca_01(), ligne_assistant("req_B", modele="claude-inconnu-9", sortie=10)]
    with pytest.raises(ModeleInconnu, match="claude-inconnu-9"):
        cout_estime(requetes(journal), TABLE_TARIFS)


def test_chaque_requete_au_tarif_de_son_modele() -> None:
    """REQ-04 : une requête d'un autre modèle (sous-agent) est valorisée au tarif de ce modèle."""
    table = TableTarifs(
        date=TABLE_TARIFS.date,
        source=TABLE_TARIFS.source,
        tarifs={
            **TABLE_TARIFS.tarifs,
            "modele-econome": Tarif(
                entree=Decimal("1"),
                sortie=Decimal("2"),
                lecture_cache=Decimal("0"),
                ecriture_cache_5m=Decimal("0"),
                ecriture_cache_1h=Decimal("0"),
            ),
        },
    )
    journal = [
        *journal_ca_01(),
        ligne_assistant("req_B", modele="modele-econome", entree=1_000_000, sortie=1_000_000),
    ]
    assert cout_estime(requetes(journal), table) == Decimal("3.40") + Decimal("3")


def test_niveau_du_dessus_de_usage_sans_iterations_ni_reflexion() -> None:
    """REQ-04 : compteurs de message.usage, sans `iterations` ni `thinking_tokens` (M1.2)."""
    usage = {
        "input_tokens": 50_000,
        "output_tokens": 100_000,
        "cache_read_input_tokens": 1_000_000,
        "cache_creation_input_tokens": 200_000,
        "cache_creation": {"ephemeral_5m_input_tokens": 200_000, "ephemeral_1h_input_tokens": 0},
        "output_tokens_details": {"thinking_tokens": 40_000},
        "iterations": [
            {
                "type": "exemple",
                "input_tokens": 50_000,
                "output_tokens": 100_000,
                "cache_read_input_tokens": 1_000_000,
                "cache_creation_input_tokens": 200_000,
                "cache_creation": {
                    "ephemeral_5m_input_tokens": 200_000,
                    "ephemeral_1h_input_tokens": 0,
                },
            }
        ],
        "service_tier": "standard",
    }
    ligne = {
        "type": "assistant",
        "requestId": "req_A",
        "message": {"model": "claude-opus-5-5", "usage": usage},
    }
    assert cout_estime(requetes([json.dumps(ligne)]), TABLE_TARIFS) == Decimal("3.40")


def test_table_livree_porte_date_source_et_tarifs_d_opus_5_5() -> None:
    """REQ-04 : la table livrée date du 2026-11-30, cite sa source, et tarife claude-opus-5-5."""
    assert TABLE_TARIFS.date == datetime.date(2026, 11, 30)
    assert TABLE_TARIFS.source == "https://platform.claude.com/docs/en/about-claude/pricing"
    assert TABLE_TARIFS.tarifs["claude-opus-5-5"] == Tarif(
        entree=Decimal("4"),
        sortie=Decimal("20"),
        lecture_cache=Decimal("0.20"),
        ecriture_cache_5m=Decimal("5"),
        ecriture_cache_1h=Decimal("8"),
    )
