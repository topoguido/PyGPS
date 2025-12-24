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

String de datos del GPS y se significado:

1. GPRMC – Recommended Minimum
$GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A

    123519 → hora UTC: 12:35:19
    A → estado: activo (A = válido, V = no válido)
    4807.038,N → latitud: 48°07.038′ Norte
    01131.000,E → longitud: 11°31.000′ Este
    022.4 → velocidad sobre el suelo en nudos
    084.4 → rumbo verdadero en grados
    230394 → fecha: 23 de marzo de 1994
    003.1,W → variación magnética
    *6A → checksum

2. GPGLL – Geographic Position (Lat/Lon)
$GPGLL,4916.45,N,12311.12,W,225444,A*31

    4916.45,N → latitud: 49°16.45′ Norte
    12311.12,W → longitud: 123°11.12′ Oeste
    225444 → hora UTC: 22:54:44
    A → estado: válido
    *31 → checksum

3. GPVTG – Course and Speed
$GPVTG,054.7,T,034.4,M,005.5,N,010.2,K*48

    054.7,T → rumbo verdadero: 54.7°
    034.4,M → rumbo magnético: 34.4°
    005.5,N → velocidad: 5.5 nudos
    010.2,K → velocidad: 10.2 km/h
    *48 → checksum

4. GPGGA – Fix Data
$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47

    123519 → hora UTC: 12:35:19
    4807.038,N → latitud
    01131.000,E → longitud
    1 → calidad del fix (0 = no fix, 1 = GPS, 2 = DGPS)
    08 → número de satélites usados
    0.9 → HDOP (precisión horizontal)
    545.4,M → altitud 545.4 m sobre el nivel del mar
    46.9,M → altura geoide sobre el WGS84
    *47 → checksum

5. GPGSA – DOP and Active Satellites
$GPGSA,A,3,04,05,09,12,24,25,29,,,,,,1.8,1.0,1.5*33

    A → modo automático
    3 → modo fix (1 = no fix, 2 = 2D, 3 = 3D)
    04,05,09,12,24,25,29 → satélites usados en la solución
    1.8 → PDOP (precisión geométrica)
    1.0 → HDOP (precisión horizontal)
    1.5 → VDOP (precisión vertical)

6. GPGSV – Satellites in View
$GPGSV,2,1,08,01,40,083,46,02,17,308,41,03,22,175,43,04,12,048,42*70

    2 → número de mensajes de este tipo (se fragmenta si hay muchos satélites)
    1 → número de este mensaje
    08 → total de satélites en vista
    Para cada satélite:
    01,40,083,46 → satélite 01, elevación 40°, azimut 83°, SNR 46 dB
    02,17,308,41 → satélite 02, elevación 17°, azimut 308°, SNR 41



El GPS obtiene la posición combinando señales de varios satélites.
Mientras más satélites tenga y más bien distribuidos estén en el cielo, mejor es la precisión.

El HDOP mide justamente esa geometría de los satélites:
Si están muy juntos en el cielo (ej. todos casi alineados), la geometría es mala → HDOP alto → más error.
Si están bien repartidos (ej. algunos al norte, otros al sur, este, oeste), la geometría es buena → HDOP bajo → menos error.

Es un factor de amplificación del error.
El receptor GPS tiene una incertidumbre básica en la medida de la distancia a cada satélite; el HDOP indica cuánto “se multiplica” ese error al calcular tu posición.

* Valores típicos de HDOP

    ≤ 1.0 → Excelente (muy buena geometría, alta precisión).
    1.0 – 2.0 → Buena.
    2.0 – 5.0 → Aceptable (uso recreativo, senderismo, etc.).
    5.0 – 10.0 → Regular, la posición puede tener error significativo.
    > 10 → Pobre, datos poco confiables.

El HDOP es aún más representativo de la calidad porque no depende solo de cuántos satélites hay, sino de cómo están distribuidos.

Número de satélites = cuántos contribuyen a la solución.
HDOP = qué tan buena es la geometría de esos satélites, y por tanto el margen de error esperado.