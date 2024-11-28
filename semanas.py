from datetime import date, timedelta


def semana_iso(dia):
    """Devuelve el ano ISO y el numero de semana del dia."""
    anio, semana, _ = dia.isocalendar()
    return anio, semana
