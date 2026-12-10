#!/usr/bin/env python3 -I
"""
modbus_baudrate_detect.py — Auto-detect serial baud rate for Modbus RTU devices.

Two detection modes:
  1. Passive: Listen on each baud rate and score printable-ASCII ratio
  2. Active:  Send a Modbus "Read Holding Register 0" request at each rate
              and check for a valid Modbus response (best for Modbus devices)

Usage:
  python3 -I modbus_baudrate_detect.py /dev/ttyUSB0
  python3 -I modbus_baudrate_detect.py /dev/ttyUSB0 --mode active --uid 1
  python3 -I modbus_baudrate_detect.py /dev/ttyUSB0 --mode passive
  python3 -I modbus_baudrate_detect.py COM8              # Windows
"""
import serial
import struct
import sys
import time
import argparse

COMMON_BAUDS = [9600, 19200, 38400, 57600, 115200, 4800, 2400, 1200]
PARITY_OPTS  = [serial.PARITY_NONE, serial.PARITY_EVEN, serial.PARITY_ODD]
PARITY_NAMES = {serial.PARITY_NONE: 'N', serial.PARITY_EVEN: 'E', serial.PARITY_ODD: 'O'}


def crc16_modbus(data: bytes) -> bytes:
    """Calculate Modbus CRC-16 (polynomial 0xA001)."""
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            if crc & 0x0001:
                crc = (crc >> 1) ^ 0xA001
            else:
                crc >>= 1
    return struct.pack('<H', crc)


def build_read_holding_request(uid: int, start: int = 0, count: int = 1) -> bytes:
    """Build Modbus RTU request: FC 03 Read Holding Registers."""
    pdu = struct.pack('>B B H H', uid, 0x03, start, count)
    return pdu + crc16_modbus(pdu)


def passive_detect(port: str, bauds: list, listen_sec: float = 1.0) -> list:
    """Listen at each baud rate and score by printable-ASCII ratio."""
    results = []
    for baud in bauds:
        for parity in PARITY_OPTS:
            try:
                ser = serial.Serial(port, baud, parity=parity, stopbits=1,
                                    bytesize=8, timeout=listen_sec)
                data = ser.read(256)
                ser.close()
                if not data:
                    continue
                printable = sum(1 for b in data if 0x20 <= b <= 0x7E or b in (0x0A, 0x0D, 0x09))
                score = printable / len(data) * 100
                if score > 10:
                    p = PARITY_NAMES[parity]
                    results.append((score, baud, p, len(data), data[:40]))
                    print(f"  {baud:>6} 8{p}1 — {score:5.1f}% printable ({len(data)} bytes)")
            except serial.SerialException:
                pass
    results.sort(key=lambda x: x[0], reverse=True)
    return results


def active_detect(port: str, uid: int, bauds: list) -> list:
    """Send Modbus FC03 request at each baud rate and check for valid response."""
    results = []
    for baud in bauds:
        for parity in PARITY_OPTS:
            try:
                ser = serial.Serial(port, baud, parity=parity, stopbits=1,
                                    bytesize=8, timeout=0.5)
                ser.reset_input_buffer()
                req = build_read_holding_request(uid)
                char_time = 10.0 / baud
                ser.write(req)
                time.sleep(char_time * 3.5 + 0.05)
                resp = ser.read(256)
                ser.close()

                if len(resp) >= 5:
                    resp_crc = crc16_modbus(resp[:-2])
                    if resp_crc == resp[-2:] and resp[0] == uid:
                        p = PARITY_NAMES[parity]
                        fc = resp[1]
                        status = "VALID RESPONSE" if fc < 0x80 else f"EXCEPTION (code {resp[2]})"
                        results.append((baud, p, fc, resp, status))
                        print(f"  [+] {baud:>6} 8{p}1 — {status} (FC 0x{fc:02X}, {len(resp)} bytes)")
            except serial.SerialException:
                pass
    return results


def main():
    parser = argparse.ArgumentParser(description='Modbus RTU baud rate auto-detection')
    parser.add_argument('port', help='Serial port (e.g. /dev/ttyUSB0 or COM8)')
    parser.add_argument('--mode', choices=['passive', 'active'], default='active',
                        help='Detection mode (default: active)')
    parser.add_argument('--uid', type=int, default=1,
                        help='Modbus Unit ID for active mode (default: 1)')
    parser.add_argument('--bauds', type=str, default=None,
                        help='Comma-separated baud rates to try (default: common rates)')
    args = parser.parse_args()

    bauds = [int(b) for b in args.bauds.split(',')] if args.bauds else COMMON_BAUDS
    print(f"[*] Port: {args.port}")
    print(f"[*] Mode: {args.mode}")
    print(f"[*] Testing baud rates: {bauds}\n")

    if args.mode == 'passive':
        print("[*] PASSIVE MODE — listening for data on the bus...")
        print("    (Device must be transmitting. Press Ctrl+C to stop.)\n")
        results = passive_detect(args.port, bauds)
        if results:
            best = results[0]
            print(f"\n[+] BEST MATCH: {best[1]} 8{best[2]}1 ({best[0]:.1f}% printable)")
            print(f"    Sample: {best[4]}")
        else:
            print("\n[-] No readable data detected at any baud rate.")
            print("    Try active mode: --mode active")
    else:
        print(f"[*] ACTIVE MODE — sending Modbus FC03 to UID {args.uid}...")
        print(f"    Testing {len(bauds)} baud rates × 3 parity settings...\n")
        results = active_detect(args.port, args.uid, bauds)
        if results:
            best = results[0]
            print(f"\n[+] DETECTED: {best[0]} 8{best[1]}1")
            print(f"    Status: {best[4]}")
            print(f"    Raw response: {best[3].hex()}")
            print(f"\n[*] Connect with:")
            print(f"    modpoll -m rtu -a {args.uid} -r 1 -c 10 -t 4 "
                  f"-b {best[0]} -p {best[1].lower()}one /dev/ttyUSB0")
        else:
            print(f"\n[-] No valid Modbus response from UID {args.uid}.")
            print(f"    Try: --uid <other_id>  or  --mode passive")


if __name__ == '__main__':
    main()
