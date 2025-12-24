import math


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
# Funciones básicas
# --------------------------

def utc_to_utc_minus_3(utc_str):
    """
    Convierte hora UTC en formato 'HHMMSS' a UTC-3
    y la devuelve como string 'HH:MM:SS'
    """

    # Extraer componentes
    hour = int(utc_str[0:2])
    minute = int(utc_str[2:4])
    second = int(utc_str[4:6])

    # Ajustar zona horaria UTC-3
    hour -= 3
    if hour < 0:
        hour += 24  # ajuste por cambio de día

    # Formatear salida
    return "{:02d}:{:02d}:{:02d}".format(hour, minute, second)

def gps_date_to_string(date_str):
    """
    Convierte fecha GPS en formato 'DDMMYY'
    a 'DD/MM/YYYY'
    """

    day = int(date_str[0:2])
    month = int(date_str[2:4])
    year = int(date_str[4:6])

    # GPS NMEA usa año con dos dígitos (asumimos 2000+)
    year += 2000

    return "{:02d}/{:02d}/{:04d}".format(day, month, year)