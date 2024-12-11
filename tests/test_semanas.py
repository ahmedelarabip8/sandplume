from datetime import date

import pytest

from semanas import semana_iso


def test_semana_iso():
    assert semana_iso(date(2024, 3, 15)) == (2024, 11)


def test_semana_iso_cruza_el_ano():
    assert semana_iso(date(2023, 1, 1)) == (2022, 52)


def test_semana_iso_tipo():
    with pytest.raises(TypeError):
        semana_iso("2024-03-15")
