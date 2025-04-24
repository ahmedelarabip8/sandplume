from datetime import date, timedelta


def semana_iso(dia):
    """Devuelve el ano ISO y el numero de semana del dia."""
    if not hasattr(dia, "isocalendar"):
        raise TypeError("dia debe ser una fecha")
    anio, semana, _ = dia.isocalendar()
    return anio, semana


def lunes_de(dia):
    """Devuelve el lunes de la semana en la que cae el dia."""
    return dia - timedelta(days=dia.weekday())
