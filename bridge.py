import socket
import time
import serial

ARDUINO_PORT = "COM13"   # Replace with your Arduino Uno COM port
BAUD_RATE = 115200
UDP_PORT = 4210

ser = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=0.1)
time.sleep(2)  # Allow Arduino Uno to reset

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", UDP_PORT))
print(f"Bridge running: Wi-Fi UDP {UDP_PORT} -> Arduino on {ARDUINO_PORT}")

try:
    while True:
        data, _ = sock.recvfrom(64)
        angle = data.decode().strip()
        if angle.isdigit():
            ser.write(f"{angle}\n".encode())
            print(f"Servo -> {angle}°")
except KeyboardInterrupt:
    print("Bridge stopped.")
finally:
    ser.close()
    sock.close()