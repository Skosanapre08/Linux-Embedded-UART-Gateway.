"""
Virtual UART Test Client
--------------------------
This lets you test gateway.py WITHOUT any real serial hardware.

It connects to the gateway over TCP (the network side of gateway.py)
and lets you type messages that get sent through, so you can see the
gateway working end-to-end.

Requirements before running this:
1. You need a virtual serial port pair set up on your machine, because
   gateway.py still needs a real or virtual SERIAL_PORT to open.
   - On Windows: install "com0com" (free, creates a pair of linked
     virtual COM ports, e.g. COM3 <-> COM4).
   - On Linux: use `socat -d -d pty,raw,echo=0 pty,raw,echo=0`
     which prints two /dev/pts/N devices linked together.
2. Point gateway.py's SERIAL_PORT at one end of that virtual pair
   (e.g. COM3), and use a serial terminal (like PuTTY or Tera Term)
   on the OTHER end (e.g. COM4) to see data arrive.

Usage:
    python virtual_uart_client.py
"""

import socket

TCP_HOST = "127.0.0.1"
TCP_PORT = 5000


def main():
    print(f"[client] Connecting to gateway at {TCP_HOST}:{TCP_PORT} ...")
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((TCP_HOST, TCP_PORT))
    print("[client] Connected! Type a message and press Enter to send.")
    print("[client] Press Ctrl+C to quit.\n")

    try:
        while True:
            msg = input("> ")
            sock.sendall((msg + "\n").encode())
    except KeyboardInterrupt:
        print("\n[client] Closing connection.")
    finally:
        sock.close()


if __name__ == "__main__":
    main()
