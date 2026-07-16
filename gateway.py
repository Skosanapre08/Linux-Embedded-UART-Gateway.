"""
Linux Embedded UART Gateway
----------------------------
Reads data from a serial (UART) port and forwards it over a TCP
network connection, and vice versa. Useful for bridging an embedded
device's serial console/data to the network.

Usage:
    python gateway.py

Edit the SETTINGS section below to match your hardware.
"""

import serial
import socket
import threading

# ============== SETTINGS (edit these) ==============
SERIAL_PORT = "COM3"      # Windows example: "COM3"  |  Linux example: "/dev/ttyUSB0"
BAUD_RATE = 9600
TCP_HOST = "0.0.0.0"      # listen on all network interfaces
TCP_PORT = 5000
# =====================================================


def serial_to_tcp(ser, conn):
    """Continuously read from serial and forward to the TCP connection."""
    while True:
        data = ser.read(1)
        if data:
            conn.sendall(data)


def tcp_to_serial(ser, conn):
    """Continuously read from the TCP connection and forward to serial."""
    while True:
        data = conn.recv(1)
        if data:
            ser.write(data)


def main():
    print(f"[gateway] Opening serial port {SERIAL_PORT} at {BAUD_RATE} baud...")
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((TCP_HOST, TCP_PORT))
    server.listen(1)
    print(f"[gateway] Waiting for a network connection on port {TCP_PORT}...")

    conn, addr = server.accept()
    print(f"[gateway] Connected to {addr}")

    t1 = threading.Thread(target=serial_to_tcp, args=(ser, conn), daemon=True)
    t2 = threading.Thread(target=tcp_to_serial, args=(ser, conn), daemon=True)
    t1.start()
    t2.start()

    print("[gateway] Running. Press Ctrl+C to stop.")
    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("\n[gateway] Shutting down.")
    finally:
        conn.close()
        ser.close()


if __name__ == "__main__":
    main()
