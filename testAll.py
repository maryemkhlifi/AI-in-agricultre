import serial
import time

# --- Configuration ---
SERIAL_PORT = "COM6"       
BAUD_RATE = 9600

# --- Connexion série ---
ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
time.sleep(2)  # Laisser le temps à l'Arduino de redémarrer

print("Lecture des données du capteur de flamme... (CTRL+C pour quitter)")

try:
    while True:
        # Lire une ligne depuis le port série
        line = ser.readline().decode('utf-8').strip()

        if line:
            print(f"🔥 Donnée reçue : {line}")
except KeyboardInterrupt:
    print("\n📴 Lecture arrêtée par l'utilisateur.")
finally:
    ser.close()
    print("🔌 Port série fermé.")
