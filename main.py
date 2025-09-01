import math
import utime
from machine import UART, Pin

# --------------------------
# Funciones de navegación
# --------------------------

def initial_bearing(lat1, lon1, lat2, lon2):
    """ Calcula rumbo inicial (norte verdadero) en grados """
    D2R = math.pi / 180.0
    R2D = 180.0 / math.pi
    phi1 = lat1 * D2R
    phi2 = lat2 * D2R
    dlam = (lon2 - lon1) * D2R

    x = math.sin(dlam) * math.cos(phi2)
    y = math.cos(phi1)*math.sin(phi2) - math.sin(phi1)*math.cos(phi2)*math.cos(dlam)
    brng = math.atan2(x, y) * R2D
    return (brng + 360.0) % 360.0

def to_magnetic(rumbo_true, declinacion):
    """ Ajusta rumbo verdadero a magnético """
    return (rumbo_true + declinacion) % 360.0

def haversine_m(lat1, lon1, lat2, lon2):
    """ Distancia entre 2 coordenadas (m) """
    R = 6371000.0   # radio Tierra en metros
    D2R = math.pi / 180.0
    dphi = (lat2 - lat1) * D2R
    dlam = (lon2 - lon1) * D2R
    phi1 = lat1 * D2R
    phi2 = lat2 * D2R

    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlam/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

# --------------------------
# Conversión NMEA → decimal
# --------------------------

def nmea_to_decimal(coord, direction):
    """
    Convierte coordenadas NMEA (ddmm.mmmm) a grados decimales
    Ej: "3125.1234", "S" -> -31.4187
    """
    if not coord or coord == "0":
        return None
    deg = int(float(coord) / 100)
    minutes = float(coord) - deg*100
    decimal = deg + minutes/60
    if direction in ['S', 'W']:
        decimal = -decimal
    return decimal

# --------------------------
# Configuración UART GPS
# --------------------------

# Para D1 Mini (ESP8266):
# RX GPS → TX D1 (GPIO1) o mejor GPIO13
# TX GPS → RX D1 (GPIO3) o mejor GPIO15
# ⚠ Ajusta según tus conexiones

uart = UART(1, baudrate=9600, tx=1, rx=3)  # tx/rx = pines del D1 Mini

# --------------------------
# Configuración de destino
# --------------------------

# Ejemplo: Obelisco (CABA)
dest_lat, dest_lon = -34.6037, -58.3816
decl = -5.71   # declinación magnética W → negativa

print("Esperando señal GPS...")

# --------------------------
# Bucle principal
# --------------------------

while True:
    if uart.any():
        try:
            line = uart.readline().decode('utf-8', errors='ignore').strip()
        except:
            continue
        
        if line.startswith("$GPRMC"):
            parts = line.split(",")
            if len(parts) > 6 and parts[2] == "A":   # "A" = datos válidos
                lat = nmea_to_decimal(parts[3], parts[4])
                lon = nmea_to_decimal(parts[5], parts[6])

                if lat and lon:
                    rumbo_true = initial_bearing(lat, lon, dest_lat, dest_lon)
                    rumbo_mag = to_magnetic(rumbo_true, decl)
                    dist_m = haversine_m(lat, lon, dest_lat, dest_lon)

                    print("Posición actual: {:.6f}, {:.6f}".format(lat, lon))
                    print("Rumbo magnético: {:.1f}°".format(rumbo_mag))
                    if dist_m >= 1000:
                        print("Distancia: {:.2f} km".format(dist_m/1000))
                    else:
                        print("Distancia: {:.1f} m".format(dist_m))
                    print("---------------------")
    utime.sleep(1)
