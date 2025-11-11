import serial
import time

ser = serial.Serial('/dev/ttyAMA0', baudrate=9600, timeout=0.5)
print("Iniciando leitura serial")

try:
    buffer = bytearray()
    while True:
        bytes_waiting = ser.in_waiting
        if bytes_waiting:
            data = ser.read(bytes_waiting)
            buffer.extend(data)

            # Procura por pacote válido no buffer: começa com 0x02 e termina com 0x03 e tamanho 14 bytes
            while len(buffer) >= 14:
                if buffer[0] == 0x02 and buffer[13] == 0x03:
                    pacote = buffer[:14]
                    tag_hex = pacote[1:11].decode('ascii')
                    print("Tag lida:", tag_hex)
                    buffer = buffer[14:]  # Remove pacote processado
                else:
                    # Remove primeiro byte inválido para tentar ressincronizar
                    buffer.pop(0)
        else:
            print("Aguardando dados...")
        time.sleep(0.3)
except KeyboardInterrupt:
    print("Programa encerrado pelo usuário")
finally:
    ser.close()
