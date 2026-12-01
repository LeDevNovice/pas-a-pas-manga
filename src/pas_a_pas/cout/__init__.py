"""Cœur pur du script de coût : journal → requêtes → coût estimé (technical.md §4.2).

Ne lit ni fichier ni horloge : reçoit les lignes d'un journal et une table des tarifs.
"""

import json
from collections.abc import Iterable
from dataclasses import dataclass
from decimal import Decimal

from pas_a_pas.cout.tarifs import TableTarifs

UN_MILLION = Decimal(1_000_000)


class ModeleInconnu(Exception):
    """Une requête nomme un modèle absent de la table des tarifs : aucun coût (REQ-06)."""

    def __init__(self, modele: str) -> None:
        super().__init__(f"Modèle absent de la table des tarifs : {modele}")
        self.modele = modele


@dataclass(frozen=True)
class Requete:
    """Un appel au modèle et ses tokens, par catégorie."""

    request_id: str
    modele: str
    entree: int
    sortie: int
    lecture_cache: int
    ecriture_cache_5m: int
    ecriture_cache_1h: int


def requetes(lignes: Iterable[str]) -> list[Requete]:
    """Les requêtes d'un journal ; la dernière ligne de chaque `requestId` fait foi."""
    resultat: dict[str, Requete] = {}
    for texte in lignes:
        ligne = json.loads(texte)
        if ligne.get("type") != "assistant":
            continue
        usage = ligne["message"]["usage"]
        detail = usage.get("cache_creation")
        if detail is None:
            # Sans détail, toute l'écriture de cache est valorisée au tarif 5 min.
            ecriture_5m, ecriture_1h = int(usage["cache_creation_input_tokens"]), 0
        else:
            ecriture_5m = int(detail["ephemeral_5m_input_tokens"])
            ecriture_1h = int(detail["ephemeral_1h_input_tokens"])
        requete = Requete(
            request_id=str(ligne["requestId"]),
            modele=str(ligne["message"]["model"]),
            entree=int(usage["input_tokens"]),
            sortie=int(usage["output_tokens"]),
            lecture_cache=int(usage["cache_read_input_tokens"]),
            ecriture_cache_5m=ecriture_5m,
            ecriture_cache_1h=ecriture_1h,
        )
        if not any(
            (requete.entree, requete.sortie, requete.lecture_cache, ecriture_5m, ecriture_1h)
        ):
            continue  # aucune consommation : ligne ignorée (REQ-09)
        resultat[requete.request_id] = requete
    return list(resultat.values())


def cout_estime(requetes: Iterable[Requete], table: TableTarifs) -> Decimal:
    """Somme des tokens × tarifs du modèle de chaque requête, en dollars US."""
    total = Decimal(0)
    for requete in requetes:
        tarif = table.tarifs.get(requete.modele)
        if tarif is None:
            raise ModeleInconnu(requete.modele)
        total += (
            requete.entree * tarif.entree
            + requete.sortie * tarif.sortie
            + requete.lecture_cache * tarif.lecture_cache
            + requete.ecriture_cache_5m * tarif.ecriture_cache_5m
            + requete.ecriture_cache_1h * tarif.ecriture_cache_1h
        ) / UN_MILLION
    return total
