# Notas de diseno

Todo va contra la norma ISO 8601: la semana empieza en lunes y la
primera del ano es la que tiene el jueves. Por eso el 1 de enero puede caer en
la semana 52 del ano anterior.

`rejilla()` empieza cada mes en el lunes anterior al dia uno y
termina en el domingo posterior al ultimo, asi que las filas siempre traen
siete fechas y algunas son del mes vecino. Es lo que hace falta para pintar un
calendario.

`limites()` acepta hasta la semana 53 sin comprobar si ese ano la
tiene: la cuenta sale del jueves de referencia y devuelve la semana siguiente
si te pasas. Para saber el tope esta `cuantas()`.
