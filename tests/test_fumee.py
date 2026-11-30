from pas_a_pas import NOM_DU_PROJET


def test_fumee() -> None:
    """Test de fumée : la suite pytest tourne dans commands.check."""
    assert NOM_DU_PROJET == "pas-a-pas-manga"
