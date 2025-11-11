import serial
import time

port = '/dev/ttyAMA0'  # ou '/dev/ttyAMA0' / '/dev/ttyS0', conforme seu sistema
baudrate = 9600

ser = serial.Serial(port, baudrate, timeout=1)
print("Testando loopback UART GPIO14 <-> GPIO15")

try:
    while True:
        ser.write(b'Teste\n')
        time.sleep(0.1)
        if ser.in_waiting > 0:
            data = ser.read(ser.in_waiting)
            print("Recebido:", data.decode('utf-8', errors='ignore'))
        time.sleep(0.5)
except KeyboardInterrupt:
    ser.close()
    print("Teste encerrado")
