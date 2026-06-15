# sandplume

![tests](https://github.com/ahmedelarabip8/sandplume/actions/workflows/tests.yml/badge.svg)

Semanas ISO, lunes de referencia y rejillas de mes.

## Uso

```python
from datetime import date

from semanas import limites, semana_iso

semana_iso(date(2024, 3, 15))  # (2024, 11)
limites(2024, 11)              # (date(2024, 3, 11), date(2024, 3, 17))
```

## Estructura

```
semanas.py  modulo principal
tests/      tests con pytest
docs/       notas de diseno
```

## API

| funcion | que devuelve |
| --- | --- |
| `semana_iso(dia)` | la pareja (ano ISO, numero de semana) del dia |
| `lunes_de(dia)` | el lunes de la semana en la que cae el dia |
| `limites(anio, semana)` | el lunes y el domingo de esa semana ISO |
| `rejilla(anio, mes)` | las semanas del mes como listas de siete fechas |
| `cuantas(anio)` | cuantas semanas ISO tiene el ano, 52 o 53 |
