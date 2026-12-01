"""Tests de la commande pas-a-pas-cout, sur une arborescence de journaux synthétique.

HOME pointe sur un dossier temporaire : le vrai `~/.claude` n'est jamais lu.
"""

import datetime
import json
from pathlib import Path

import pytest

from pas_a_pas.cout import script
from pas_a_pas.cout.script import main
from pas_a_pas.cout.tarifs import TABLE_TARIFS, TableTarifs

DOSSIER_ANALYSE = "/home/gregory/analyses/case-1"


@pytest.fixture
def maison(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Un HOME temporaire, avec son dossier de journaux vide."""
    home = tmp_path / "home"
    (home / ".claude" / "projects").mkdir(parents=True)
    monkeypatch.setenv("HOME", str(home))
    return home


def ligne_assistant(
    cwd: str,
    request_id: str,
    modele: str = "claude-opus-5-5",
    entree: int = 0,
    sortie: int = 0,
    lecture_cache: int = 0,
    ecriture_cache_5m: int = 0,
) -> str:
    """Une ligne `assistant` synthétique au format observé en M1.2."""
    usage = {
        "input_tokens": entree,
        "output_tokens": sortie,
        "cache_read_input_tokens": lecture_cache,
        "cache_creation_input_tokens": ecriture_cache_5m,
        "cache_creation": {
            "ephemeral_5m_input_tokens": ecriture_cache_5m,
            "ephemeral_1h_input_tokens": 0,
        },
    }
    return json.dumps(
        {
            "type": "assistant",
            "cwd": cwd,
            "requestId": request_id,
            "message": {"model": modele, "usage": usage},
        }
    )


def ligne_utilisateur(cwd: str) -> str:
    return json.dumps({"type": "user", "cwd": cwd, "message": {"role": "user"}})


def ecrire(chemin: Path, lignes: list[str]) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text("".join(f"{ligne}\n" for ligne in lignes), encoding="utf-8")


def session(maison: Path, dossier_encode: str, nom: str) -> Path:
    """Le chemin du journal d'une session principale (arborescence de M1.2)."""
    return maison / ".claude" / "projects" / dossier_encode / f"{nom}.jsonl"


def sous_agent(maison: Path, dossier_encode: str, nom_session: str, agent: str) -> Path:
    """Le chemin du journal d'un sous-agent de la session (arborescence de M1.2)."""
    return (
        maison
        / ".claude"
        / "projects"
        / dossier_encode
        / nom_session
        / "subagents"
        / f"agent-{agent}.jsonl"
    )


def lignes_ca_01(cwd: str) -> list[str]:
    return [
        ligne_utilisateur(cwd),
        ligne_assistant(
            cwd,
            "req_A",
            entree=50_000,
            sortie=100_000,
            lecture_cache=1_000_000,
            ecriture_cache_5m=200_000,
        ),
    ]


def test_ca_01_cout_estime_du_journal_du_dossier_d_analyse(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-01, CA-01 : la session du dossier d'analyse coûte « 3,40 $ »."""
    ecrire(session(maison, "-home-gregory-analyses-case-1", "s1"), lignes_ca_01(DOSSIER_ANALYSE))
    code = main([DOSSIER_ANALYSE])
    sortie = capsys.readouterr()
    assert code == 0, sortie.err
    assert f"{DOSSIER_ANALYSE} : 3,40 $" in sortie.out.splitlines()


def test_ca_07_aucun_journal_pour_le_dossier_d_analyse(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-07, CA-07 : arrêt en erreur, message avec le dossier d'analyse et le dossier parcouru."""
    code = main(["/home/gregory/analyses/case-9"])
    sortie = capsys.readouterr()
    assert code != 0
    assert "/home/gregory/analyses/case-9" in sortie.err
    assert str(maison / ".claude" / "projects") in sortie.err
    assert sortie.out == ""


def test_journaux_d_un_autre_dossier_de_travail_non_comptes(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-01 : seuls comptent les journaux dont le dossier de travail est ce dossier d'analyse."""
    ecrire(session(maison, "-home-gregory-analyses-case-1", "s1"), lignes_ca_01(DOSSIER_ANALYSE))
    autre = "/home/gregory/analyses/case-10"
    ecrire(
        session(maison, "-home-gregory-analyses-case-10", "s2"),
        [ligne_utilisateur(autre), ligne_assistant(autre, "req_B", sortie=1_000_000)],
    )
    code = main([DOSSIER_ANALYSE])
    sortie = capsys.readouterr()
    assert code == 0, sortie.err
    assert f"{DOSSIER_ANALYSE} : 3,40 $" in sortie.out.splitlines()


def test_ca_04_journaux_des_sous_agents_comptes(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-02, CA-04 : session principale à 1,00 $ et sous-agent à 2,00 $ → « 3,00 $ »."""
    encode = "-home-gregory-analyses-case-1"
    ecrire(
        session(maison, encode, "s1"),
        [ligne_assistant(DOSSIER_ANALYSE, "req_A", sortie=50_000)],
    )
    ecrire(
        sous_agent(maison, encode, "s1", "a1"),
        [ligne_assistant(DOSSIER_ANALYSE, "req_B", sortie=100_000)],
    )
    code = main([DOSSIER_ANALYSE])
    sortie = capsys.readouterr()
    assert code == 0, sortie.err
    assert f"{DOSSIER_ANALYSE} : 3,00 $" in sortie.out.splitlines()


def test_ca_05_date_et_source_de_la_table_des_tarifs_affichees(
    maison: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """REQ-05, CA-05 : avec le coût, la date 2026-09-22 et la source de la table des tarifs."""
    source = "https://platform.claude.com/docs/en/about-claude/pricing"
    table = TableTarifs(date=datetime.date(2026, 9, 22), source=source, tarifs=TABLE_TARIFS.tarifs)
    monkeypatch.setattr(script, "TABLE_TARIFS", table)
    ecrire(session(maison, "-home-gregory-analyses-case-1", "s1"), lignes_ca_01(DOSSIER_ANALYSE))
    code = main([DOSSIER_ANALYSE])
    sortie = capsys.readouterr()
    assert code == 0, sortie.err
    assert "2026-09-22" in sortie.out
    assert source in sortie.out


def dossiers_estimes(maison: Path, couts_en_cents: list[int]) -> list[str]:
    """Un dossier d'analyse par coût ; la sortie coûte 20 $ le million, soit 50 000 tokens le $."""
    dossiers = []
    for numero, cents in enumerate(couts_en_cents):
        dossier = f"/home/gregory/analyses/case-{numero}"
        ecrire(
            session(maison, f"-home-gregory-analyses-case-{numero}", f"s{numero}"),
            [ligne_assistant(dossier, f"req_{numero}", sortie=cents * 500)],
        )
        dossiers.append(dossier)
    return dossiers


@pytest.mark.parametrize(
    ("couts_en_cents", "mediane"),
    [([410, 530, 900], "5,30 $"), ([400, 500, 600, 900], "5,50 $")],
)
def test_ca_08_mediane_des_couts_estimes(
    maison: Path, capsys: pytest.CaptureFixture[str], couts_en_cents: list[int], mediane: str
) -> None:
    """REQ-08, CA-08 : 4,10, 5,30 et 9,00 $ → « 5,30 $ » ; 4, 5, 6 et 9 $ → « 5,50 $ »."""
    code = main(dossiers_estimes(maison, couts_en_cents))
    sortie = capsys.readouterr()
    assert code == 0, sortie.err
    assert f"Médiane des coûts estimés : {mediane}" in sortie.out.splitlines()


def test_pas_de_mediane_pour_un_seul_dossier_d_analyse(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-08 : la médiane n'est affichée que pour plusieurs dossiers d'analyse."""
    code = main(dossiers_estimes(maison, [410]))
    sortie = capsys.readouterr()
    assert code == 0, sortie.err
    assert "Médiane" not in sortie.out


def test_ca_06_modele_absent_de_la_table_arret_sans_montant(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-06, CA-06 : `claude-inconnu-9` → arrêt en erreur qui le nomme, aucun montant affiché."""
    ecrire(
        session(maison, "-home-gregory-analyses-case-1", "s1"),
        [
            *lignes_ca_01(DOSSIER_ANALYSE),
            ligne_assistant(DOSSIER_ANALYSE, "req_B", modele="claude-inconnu-9", sortie=10),
        ],
    )
    code = main([DOSSIER_ANALYSE])
    sortie = capsys.readouterr()
    assert code != 0
    assert "claude-inconnu-9" in sortie.err
    assert sortie.out == ""


def test_ca_07_un_dossier_sans_journal_parmi_plusieurs_aucun_chiffre_partiel(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-07, CA-07 : un dossier sans journal parmi plusieurs → arrêt, aucun coût sur la sortie."""
    dossiers = [*dossiers_estimes(maison, [410, 530]), "/home/gregory/analyses/case-9"]
    code = main(dossiers)
    sortie = capsys.readouterr()
    assert code != 0
    assert "/home/gregory/analyses/case-9" in sortie.err
    assert sortie.out == ""


def test_dossier_d_analyse_relatif_ou_avec_barre_finale(
    maison: Path,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """REQ-01 : `.` ou `case-1/` désignent le même dossier que le `cwd` absolu des journaux."""
    dossier = tmp_path / "analyses" / "case-1"
    dossier.mkdir(parents=True)
    ecrire(session(maison, "-tmp-analyses-case-1", "s1"), lignes_ca_01(str(dossier)))
    monkeypatch.chdir(dossier)
    for argument in (".", f"{dossier}/"):
        code = main([argument])
        sortie = capsys.readouterr()
        assert code == 0, sortie.err
        assert f"{dossier} : 3,40 $" in sortie.out.splitlines()


def test_sans_dossier_d_analyse_arret_en_erreur(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-01 : lancé sans dossier d'analyse, le script s'arrête en erreur sans rien chiffrer."""
    code = main([])
    sortie = capsys.readouterr()
    assert code != 0
    assert "pas-a-pas-cout" in sortie.err
    assert sortie.out == ""


def test_ligne_illisible_d_un_journal_d_un_autre_dossier_ignoree(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-07 : une ligne tronquée dans le journal d'un autre dossier n'empêche pas la recherche."""
    autre = session(maison, "-autre", "s2")
    ecrire(autre, [ligne_utilisateur("/autre")])
    with autre.open("a", encoding="utf-8") as flux:
        flux.write('{"type": "assis')
    code = main(["/home/gregory/analyses/case-9"])
    sortie = capsys.readouterr()
    assert code != 0
    assert "/home/gregory/analyses/case-9" in sortie.err
    assert "Traceback" not in sortie.err
    assert sortie.out == ""


def test_ligne_illisible_d_un_journal_du_dossier_arret_sans_montant(
    maison: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-01 : une ligne illisible dans un journal du dossier → arrêt qui nomme ce journal."""
    journal = session(maison, "-home-gregory-analyses-case-1", "s1")
    ecrire(journal, lignes_ca_01(DOSSIER_ANALYSE))
    with journal.open("a", encoding="utf-8") as flux:
        flux.write('{"type": "assis')
    code = main([DOSSIER_ANALYSE])
    sortie = capsys.readouterr()
    assert code != 0
    assert str(journal) in sortie.err
    assert sortie.out == ""
