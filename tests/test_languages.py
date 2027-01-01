import pytest

from pc.languages import TEXTS


@pytest.mark.parametrize("language", TEXTS)
def test_each_language_has_all_the_texts(language):
    assert TEXTS[language].keys() == TEXTS["es"].keys()
    assert all(TEXTS[language].values())
