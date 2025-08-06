"""Semanas ISO y rejillas de calendario sin sorpresas."""

from __future__ import annotations

from datetime import date, timedelta

__all__ = ["limites", "lunes_de", "semana_iso"]


def semana_iso(dia: date) -> tuple[int, int]:
    """Devuelve el ano ISO y el numero de semana del dia."""
    if not hasattr(dia, "isocalendar"):
        raise TypeError("dia debe ser una fecha")
    anio, semana, _ = dia.isocalendar()
    return anio, semana


def lunes_de(dia: date) -> date:
    """Devuelve el lunes de la semana en la que cae el dia."""
    return dia - timedelta(days=dia.weekday())


def limites(anio: int, semana: int) -> tuple[date, date]:
    """Devuelve el lunes y el domingo de esa semana ISO."""
    if not 1 <= semana <= 53:
        raise ValueError("semana debe estar entre 1 y 53")
    cuarto = date(anio, 1, 4)
    lunes = (cuarto - timedelta(days=cuarto.weekday())
             + timedelta(weeks=semana - 1))
    return lunes, lunes + timedelta(days=6)
