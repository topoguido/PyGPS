Placa GPS: NEO-6M-0-001

En MicroPython podemos leer los datos NMEA desde el GPS por UART, extraer latitud/longitud, y calcular rumbo magnético + distancia al destino.

Este ejemplo:

Usa UART para leer al NEO-6M.
Convierte coordenadas NMEA a decimales.
Calcula rumbo verdadero, lo ajusta con tu declinación magnética (-5.71°) y calcula la distancia en metros/km.

En ESP8266 (D1 Mini) tenés que elegir bien los pines de UART(1, tx, rx).
Lo más seguro: tx=1 (GPIO1), rx=3 (GPIO3) → son los mismos del puerto serie principal, pero funcionan.
Si querés usar otros pines, ojo: en ESP8266 no todos soportan UART completo.
Si usás ESP32 versión D1 Mini, podés mapear libremente tx y rx.
El GPS necesita cielo abierto unos minutos para fijar satélites.
El código imprime en consola vía print().

📌 Con esto vas a ver en la consola del ESP:
✅ Latitud y longitud actual
✅ Rumbo magnético hacia tu destino (para tu brújula manual)
✅ Distancia en metros o km


Cálculo de deriva magnética (super importante)
https://www.ngdc.noaa.gov/geomag/calculators/magcalc.shtml?
