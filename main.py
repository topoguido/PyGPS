import math
import utime
from gpsData import gpsValues
from machine import UART, Pin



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

gpsData = gpsValues()

# --------------------------
# Bucle principal
# --------------------------

while True:
    if uart.any():
        try:
            line = uart.readline().decode('utf-8', errors='ignore').strip()
        except:
            continue
        
        gpsData.readGPSData(line)
        if gpsData.dataOk:
            # Datos válidos para imprimir
            
        else:
            continue
        
    utime.sleep(1)
