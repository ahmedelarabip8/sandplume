# sandplume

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
