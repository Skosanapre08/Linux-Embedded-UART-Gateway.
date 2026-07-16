# Linux Embedded UART Gateway

A simple gateway that bridges a serial (UART) connection to the network over TCP.
Data sent on the serial port gets forwarded to a network client, and data sent by
the network client gets forwarded out the serial port. This is useful for exposing
an embedded device's serial interface over the network.

## Files

- `gateway.py` — the main program. Opens a serial port and a TCP socket, and
  forwards data between them.
- `virtual_uart_client.py` — a test client so you can try the gateway out
  without needing real embedded hardware.
- `requirements.txt` — Python packages needed.

## Setup

1. Install Python 3 if you don't already have it.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Open `gateway.py` and edit the settings near the top:
   ```python
   SERIAL_PORT = "COM3"      # or "/dev/ttyUSB0" on Linux
   BAUD_RATE = 9600
   TCP_PORT = 5000
   ```

## Running

```
python gateway.py
```

It will open the serial port and wait for a network connection on the port
you set (default 5000).

## Testing without real hardware

You can test this without any embedded device attached:

- **Windows:** install [com0com](https://sourceforge.net/projects/com0com/), a
  free tool that creates a pair of linked virtual COM ports (e.g. COM3 <-> COM4).
- **Linux:** run `socat -d -d pty,raw,echo=0 pty,raw,echo=0` to create a linked
  pair of virtual serial devices.

Point `gateway.py` at one end of the pair, then use a serial terminal program
(like PuTTY, Tera Term, or `screen`) on the other end to watch data arrive.

Then, in a separate terminal, run:
```
python virtual_uart_client.py
```
Type a message and press Enter — it will travel through the gateway and appear
on the serial terminal on the other end.

## License

MIT
