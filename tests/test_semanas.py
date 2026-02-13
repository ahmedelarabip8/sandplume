from datetime import date

import pytest

from semanas import cuantas, limites, lunes_de, rejilla, semana_iso


def test_semana_iso():
    assert semana_iso(date(2024, 3, 15)) == (2024, 11)


def test_semana_iso_cruza_el_ano():
    assert semana_iso(date(2023, 1, 1)) == (2022, 52)


def test_semana_iso_tipo():
    with pytest.raises(TypeError):
        semana_iso("2024-03-15")


def test_lunes_de():
    assert lunes_de(date(2024, 3, 15)) == date(2024, 3, 11)


def test_lunes_de_deja_el_lunes():
    assert lunes_de(date(2024, 3, 11)) == date(2024, 3, 11)


def test_limites():
    assert limites(2024, 11) == (date(2024, 3, 11), date(2024, 3, 17))


def test_limites_cuadra_con_semana_iso():
    lunes, domingo = limites(2024, 11)
    assert semana_iso(lunes) == semana_iso(domingo) == (2024, 11)


def test_limites_semana_invalida():
    with pytest.raises(ValueError):
        limites(2024, 0)
    with pytest.raises(ValueError):
        limites(2024, 54)


def test_rejilla():
    filas = rejilla(2024, 3)
    assert len(filas) == 5
    assert filas[0][0] == date(2024, 2, 26)


def test_rejilla_cubre_el_mes():
    filas = rejilla(2024, 12)
    dias = [d for fila in filas for d in fila]
    assert date(2024, 12, 1) in dias and date(2024, 12, 31) in dias
    assert all(len(fila) == 7 for fila in filas)


def test_cuantas():
    assert cuantas(2020) == 53
    assert cuantas(2024) == 52


def test_cuantas_solo_da_52_o_53():
    assert {cuantas(a) for a in range(2000, 2040)} == {52, 53}
