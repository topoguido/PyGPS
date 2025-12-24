from dataProcess import *

class gpsValues:
    
    def __init__(self):
    
        self.latitude = ''
        self.longitude = ''
        self.date = ''
        self.time = ''
        self.sats = ''
        self.hdop = ''
        self.altitude = ''
        self.alt_over_WGS84 = ''
        self.fix = ''
        self.dataOk = False

    def readGPSData(self,line):
        if line.startswith("$GPRMC"):
            # Procesa datos de latitud/longittud
            # Ejemplo:  $GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A
            # 123519 → hora UTC: 12:35:19
            # A → estado: activo (A = válido, V = no válido)
            # 4807.038,N → latitud: 48°07.038′ Norte
            # 01131.000,E → longitud: 11°31.000′ Este
            # 022.4 → velocidad sobre el suelo en nudos
            # 084.4 → rumbo verdadero en grados
            # 230394 → fecha: 23 de marzo de 1994
            # 003.1,W → variación magnética
            # *6A → checksum
            
            parts = line.split(",")
            if len(parts) > 6 and parts[2] == "A":   # "A" = datos válidos
                
                self.date = gps_date_to_string(parts[7])
                self.time = utc_to_utc_minus_3(parts[1])
                self.lat = nmea_to_decimal(parts[3], parts[4])
                self.lon = nmea_to_decimal(parts[5], parts[6])

                # Este codigo deberia llevarlo a una funcion futura que calcule destino
                # if lat and lon:
                #     rumbo_true = initial_bearing(lat, lon, dest_lat, dest_lon)
                #     rumbo_mag = to_magnetic(rumbo_true, decl)
                #     dist_m = haversine_m(lat, lon, dest_lat, dest_lon)

                #     print("Posición actual: {:.6f}, {:.6f}".format(lat, lon))
                #     print("Rumbo magnético: {:.1f}°".format(rumbo_mag))
                #     if dist_m >= 1000:
                #         print("Distancia: {:.2f} km".format(dist_m/1000))
                #     else:
                #         print("Distancia: {:.1f} m".format(dist_m))
                #     print("---------------------")
        
        elif line.startswith("$GPGGA"):
            # Procesa datos de hdop y cantidad de satelites
            # Ejemplo: $GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47
            # 123519 → hora UTC: 12:35:19
            # 4807.038,N → latitud
            # 01131.000,E → longitud
            # 1 → calidad del fix (0 = no fix, 1 = GPS, 2 = DGPS)
            # 08 → número de satélites usados
            # 0.9 → HDOP (precisión horizontal)
            # 545.4,M → altitud 545.4 m sobre el nivel del mar
            # 46.9,M → altura geoide sobre el WGS84
            # *47 → checksum

            self.fix = parts[4]
            self.sats = parts[5]
            self.hdop = parts[6]
            self.altitude = parts[7]
            self.alt_over_WGS84 = parts[8]
    