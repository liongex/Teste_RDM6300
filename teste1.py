import rdm6300
import time

reader = rdm6300.Reader('/dev/ttyAMA0')
print("Please insert an RFID card")

try:
    while True:
        card = reader.read()
        a=1
        if card:
            print(f"[{card.value}] read card {card}")
            a=0
        if a == 1 :
            print("Waiting for card...")
        time.sleep(0.5)
except KeyboardInterrupt:
    print("Script stopped")
