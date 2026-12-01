"""Commande `pas-a-pas-cout <dossier_analyse>…` : lit les journaux, appelle le cœur, affiche."""

import json
import statistics
import sys
from collections.abc import Sequence
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from pas_a_pas.cout import ModeleInconnu, cout_estime, requetes
from pas_a_pas.cout.tarifs import TABLE_TARIFS


def dossier_de_travail(texte: str) -> object:
    """Le `cwd` d'une ligne de journal ; None si la ligne est illisible (tronquée, par exemple)."""
    try:
        ligne = json.loads(texte)
    except ValueError:
        return None
    return ligne.get("cwd") if isinstance(ligne, dict) else None


def journaux(dossier_journaux: Path, dossier_analyse: str) -> list[Path]:
    """Les journaux des sessions de ce dossier d'analyse et de leurs sous-agents.

    Une session en est si une ligne de son journal a ce dossier pour dossier de travail ; ses
    sous-agents sont dans `<session>/subagents/*.jsonl` (arborescence observée en M1.2).
    """
    sessions = [
        journal
        for journal in sorted(dossier_journaux.glob("*/*.jsonl"))
        if any(
            dossier_de_travail(texte) == dossier_analyse
            for texte in journal.read_text(encoding="utf-8", errors="replace").splitlines()
        )
    ]
    return [
        journal
        for session in sessions
        for journal in [session, *sorted(session.with_suffix("").glob("subagents/*.jsonl"))]
    ]


def dollars(montant: Decimal) -> str:
    """Un montant arrondi au cent, écrit à la française : « 3,40 $ »."""
    return f"{montant.quantize(Decimal('0.01'), ROUND_HALF_UP)} $".replace(".", ",")


def main(arguments: Sequence[str] | None = None) -> int:
    """Affiche le coût estimé de chaque dossier d'analyse ; 0 si tout va bien."""
    # Le `cwd` des journaux est un chemin absolu : on y ramène chaque argument.
    dossiers = [str(Path(d).resolve()) for d in (sys.argv[1:] if arguments is None else arguments)]
    if not dossiers:
        print("Usage : pas-a-pas-cout <dossier_analyse>…", file=sys.stderr)
        return 2
    dossier_journaux = Path.home() / ".claude" / "projects"
    couts: dict[str, Decimal] = {}
    for dossier in dossiers:
        trouves = journaux(dossier_journaux, dossier)
        if not trouves:
            print(
                f"Aucun journal n'a pour dossier de travail {dossier} "
                f"(dossier de journaux parcouru : {dossier_journaux}).",
                file=sys.stderr,
            )
            return 1
        lues = []
        for journal in trouves:
            try:
                lues += requetes(journal.read_text(encoding="utf-8").splitlines())
            except (ValueError, KeyError, TypeError, AttributeError) as erreur:
                print(
                    f"Journal illisible : {journal} ({erreur!r} ; dossier d'analyse : {dossier}).",
                    file=sys.stderr,
                )
                return 1
        try:
            couts[dossier] = cout_estime(lues, TABLE_TARIFS)
        except ModeleInconnu as erreur:
            print(f"{erreur} (dossier d'analyse : {dossier}).", file=sys.stderr)
            return 1
    for dossier, cout in couts.items():
        print(f"{dossier} : {dollars(cout)}")
    if len(couts) > 1:
        print(f"Médiane des coûts estimés : {dollars(statistics.median(couts.values()))}")
    print(
        "Coût estimé en dollars US, table des tarifs du "
        f"{TABLE_TARIFS.date.isoformat()} (source : {TABLE_TARIFS.source})."
    )
    return 0
