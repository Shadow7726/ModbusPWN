<div align="center">

<a href="https://github.com/Shadow7726/ModbusPWN">
  <img src=".github/banner.svg" alt="ModbusPWN" width="100%"/>
</a>

<br/><br/>

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Modbus RTU](https://img.shields.io/badge/Modbus-RTU%20%7C%20Serial-FF6B35?style=for-the-badge)](https://modbus.org)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-blue?style=for-the-badge)]()
[![ICS/SCADA](https://img.shields.io/badge/ICS-SCADA-red?style=for-the-badge)]()
[![PySerial](https://img.shields.io/badge/pyserial-3.5+-yellow?style=for-the-badge)](https://pypi.org/project/pyserial/)
[![PyInstaller](https://img.shields.io/badge/PyInstaller-.exe%20Ready-orange?style=for-the-badge)](https://pyinstaller.org)

**Advanced Modbus RTU Serial Protocol Analyzer & Security Assessment Tool**

*Like Wireshark for the Modbus serial bus — capture, decode, alert, replay.*

[Features](#features) · [Install Guide](INSTALL.md) · [COM Pair Setup](#com-pair-proxy-windows) · [Usage](#usage) · [Build .exe](#build-standalone-exe)

</div>

---

> **First time?** Read the **[Step-by-Step Installation Guide](INSTALL.md)** — covers Python, com0com setup, port configuration, and running the tool with screenshots.

---

## Overview

**ModbusPWN Monitor** is a professional-grade Modbus RTU serial protocol analyzer built for ICS/SCADA security assessments. It operates as a **transparent proxy** between your technician tool (.exe) and the PLC, intercepting and decoding every Modbus transaction in real-time without disrupting operations.

```
┌──────────────┐     ┌───────────────────────────┐     ┌──────────┐
│ Physical PLC │◄───►│   ModbusPWN Monitor Pro   │◄───►│ Tech.exe │
│   (RS-485)   │     │  Capture · Decode · Alert  │     │ (COM11)  │
│    COM3      │     │        (COM10)              │     │          │
└──────────────┘     └───────────────────────────┘     └──────────┘
                        │          │          │
                   Live Display  Alerts   Capture Files
                   (colored)    (writes)  (.json/.csv/.hex)
```

## Features

<table>
<tr>
<td width="50%">

### Protocol Analysis
- Real-time frame decode with colored dashboard
- All standard function codes (FC1-6, 8, 15-17, 22-24, 43)
- FC8 Diagnostics — all 20 sub-functions decoded
- Exception response identification and alerting
- CRC-16/Modbus validation on every frame
- Transaction matching with latency measurement

</td>
<td width="50%">

### Security Monitoring
- **WRITE operation alerting** with risk classification
- Register change tracking and anomaly detection
- Force Listen Only (FC8/Sub4) critical alert
- Restart Communications (FC8/Sub1) detection
- Clear Counters (FC8/Sub10) evidence removal alert
- Full security audit report generation

</td>
</tr>
<tr>
<td>

### Proxy Modes
- **COM Pair** — com0com virtual port (Windows .exe tools)
- **PTY** — pseudo-terminal pairs (Linux)
- **TCP Bridge** — cross-platform TCP-to-serial
- **Passive Tap** — read-only second adapter on bus

</td>
<td>

### Capture & Replay
- Save to JSON + CSV + hex dump simultaneously
- Replay captures to serial port or Modbus TCP target
- Speed control (0.1x slow-mo to 10x fast-forward)
- UID and function code filtering
- Offline analysis with audit report generation

</td>
</tr>
</table>

## Quick Start

### Requirements

```bash
pip install pyserial
```

### Run Interactive Mode

```bash
python modbus_monitor_pro.py -i
```

```
╔════════════════════════════════════════════════════════════════╗
║       ModbusPWN Monitor Pro v1.0.0                             ║
║       Advanced Modbus Serial Analyzer & Security Tool         ║
║       ICS/SCADA White-Hat Security Assessment                 ║
╚════════════════════════════════════════════════════════════════╝

  Select mode:
    [1] COM Pair Proxy     Windows: .exe keeps real COM (com0com)
    [2] PTY Proxy          Linux: virtual /dev/pts/X
    [3] TCP Bridge Proxy   Cross-platform: tool uses TCP
    [4] Passive Tap        Second adapter, read-only
    [5] Replay Capture     Replay a .json capture file
    [6] Analyze Capture    Deep analysis + audit report
```

## COM Pair Proxy (Windows)

The killer feature for Windows .exe technician tools that require a real COM port.

### How It Works

```
┌───────────┐    RS-485    ┌──────────────────────────┐   com0com    ┌──────────┐
│    PLC    │◄────────────►│  ModbusPWN Monitor       │◄────────────►│ Tech.exe │
│           │    COM3      │  (opens COM10)            │   COM10↔11  │ (COM11)  │
└───────────┘              │                           │              └──────────┘
                           │  All traffic captured     │
                           │  Zero latency added       │
                           │  Tech .exe sees COM11     │
                           └──────────────────────────┘
```

### Setup

**1. Install com0com** (virtual COM port driver):
> https://sourceforge.net/projects/com0com/

**2. Create a COM port pair:**
```cmd
setupc.exe install PortName=COM10 PortName=COM11
```

**3. Run the monitor on your end (COM10):**
```bash
python modbus_monitor_pro.py --port COM3 --proxy com --virtual-port COM10
```

**4. Point the technician .exe to COM11** — it thinks it's talking directly to the PLC.

## Usage

### CLI Examples

```bash
# COM pair proxy (Windows .exe tool)
python modbus_monitor_pro.py --port COM3 --proxy com --virtual-port COM10

# Linux PTY proxy
python modbus_monitor_pro.py --port /dev/ttyUSB0 --proxy pty

# TCP bridge
python modbus_monitor_pro.py --port COM3 --proxy tcp --tcp-port 50200

# Passive tap (read-only second adapter)
python modbus_monitor_pro.py --port /dev/ttyUSB1 --passive

# With verbose decode + hex dump + write-only filter
python modbus_monitor_pro.py --port COM3 --proxy com --virtual-port COM10 -v --hex -w

# Filter specific unit ID
python modbus_monitor_pro.py --port COM3 --passive --uid 1

# Replay capture to serial
python modbus_monitor_pro.py --replay capture.json --port COM3 --speed 2.0

# Replay to Modbus TCP target
python modbus_monitor_pro.py --replay capture.json --tcp-target 192.168.1.100:502

# Offline analysis + audit report
python modbus_monitor_pro.py --analyze capture.json
```

### CLI Flags

| Flag | Description |
|------|-------------|
| `--port`, `-p` | Physical serial port (COM3, /dev/ttyUSB0) |
| `--baud`, `-b` | Baud rate (default: 9600) |
| `--parity` | N / E / O (default: N) |
| `--proxy` | Proxy mode: `com`, `pty`, `tcp` |
| `--virtual-port` | com0com port (your end, e.g. COM10) |
| `--tcp-port` | TCP bridge port (default: 50200) |
| `--passive` | Read-only passive tap |
| `--replay FILE` | Replay a capture file |
| `--analyze FILE` | Analyze capture + generate audit report |
| `--verbose`, `-v` | Verbose field-level decode |
| `--hex` | Show raw hex dump per frame |
| `--writes-only`, `-w` | Only show WRITE operations |
| `--uid`, `-u` | Filter by unit ID |
| `--speed` | Replay speed multiplier |
| `--output`, `-o` | Output capture filename |
| `-i` | Interactive menu mode |

## Live Dashboard Output

```
    #             Time  Dir  UID   FC  Function                    Cat    CRC      Lat  Details
────────────────────────────────────────────────────────────────────────────────────────────────
    1  14:23:01.234567  →TX    1    3  Read Holding Registers     READ   OK              Read holding_regs @ 0..9
    2  14:23:01.248123  ←RX    1    3  Read Holding Registers     READ   OK    13.6ms  Response: [100, 200, 0, 0, 512, 1024, 0, 0]
    3  14:23:02.100000  →TX    1   16  Write Multiple Registers   WRITE  OK              Write 2 regs @ 100 = [10, 258]
    4  14:23:02.115400  ←RX    1   16  Write Multiple Registers   WRITE  OK    15.4ms  ACK: 2 regs @ 100
    5  14:23:03.050000  →TX    1    8  Diagnostics                DIAG   OK              Diag: Force Listen Only !! FORCE LISTEN ONLY
```

- **→TX** (yellow) = Request to PLC | **←RX** (green) = Response from PLC
- **WRITE** ops highlighted in red with HIGH risk
- **Exceptions** in red background
- **Latency** color-coded: green <100ms, yellow <1000ms, red >1000ms
- **CRC** validation on every frame

## Security Audit Report

The analyzer auto-generates a comprehensive audit report:

```
════════════════════════════════════════════════════════════════════════
  MODBUS SERIAL SECURITY AUDIT REPORT
  Generated: 2024-12-10 14:30:00
════════════════════════════════════════════════════════════════════════

1. SESSION SUMMARY
   Duration:       300s (5.0 min)
   Total Requests: 1,247
   Write Operations: 23

2. DISCOVERED DEVICES
   UID   1: 1200 requests
   UID   2: 47 requests

3. SECURITY FINDINGS
   [CRITICAL] — 1 finding
     Force Listen Only command detected

   [HIGH] — 23 findings
     Register write operations (unrestricted)

4. RISK ASSESSMENT
   Authentication:     NONE
   Encryption:         NONE
   Write Access:       UNRESTRICTED
   Replay Vulnerable:  YES

   OVERALL RISK: CRITICAL
════════════════════════════════════════════════════════════════════════
```

## Build Standalone .exe

### Windows

```cmd
REM 1. Install Python 3.10-3.12 from python.org
REM 2. Run the build script:
build_exe.bat

REM Output: dist\ModbusPWN-Monitor.exe
```

### Linux

```bash
chmod +x build_exe.sh
./build_exe.sh
# Output: dist/ModbusPWN-Monitor
```

### Manual Build

```bash
pip install pyserial pyinstaller
pyinstaller --onefile --name ModbusPWN-Monitor modbus_monitor_pro.py
```

## Repository Structure

```
ModbusPWN/
├── .github/
│   └── banner.svg                  # Repo banner
├── modbus-pentest-scripts/
│   ├── modbus_monitor_pro.py       # Main tool — standalone analyzer
│   ├── 11_serial_monitor.py        # Full serial monitor with proxy engine
│   ├── ModbusPWN-Monitor.spec      # PyInstaller spec file
│   ├── build_exe.bat               # Windows .exe build script
│   └── build_exe.sh                # Linux binary build script
├── .gitignore
├── INSTALL.md                      # Step-by-step installation guide
└── README.md
```

## Decoded Function Codes

| FC | Name | Category | Risk |
|----|------|----------|------|
| 01 | Read Coils | READ | LOW |
| 02 | Read Discrete Inputs | READ | LOW |
| 03 | Read Holding Registers | READ | LOW |
| 04 | Read Input Registers | READ | LOW |
| 05 | Write Single Coil | WRITE | **HIGH** |
| 06 | Write Single Register | WRITE | **HIGH** |
| 08 | Diagnostics (20 sub-functions) | DIAG | INFO |
| 15 | Write Multiple Coils | WRITE | **HIGH** |
| 16 | Write Multiple Registers | WRITE | **HIGH** |
| 17 | Report Slave ID | DIAG | INFO |
| 22 | Mask Write Register | WRITE | **HIGH** |
| 23 | Read/Write Multiple Regs | RD/WR | MED |
| 43 | MEI Transport | DIAG | INFO |

## Capture Output Formats

Each session saves three files automatically:

| Format | Contents | Use |
|--------|----------|-----|
| `.json` | Full frame data + metadata + decoded fields | Replay, scripting, deep analysis |
| `.csv` | Tabular frame summary | Excel, data analysis |
| `.hex` | Raw hex dump per frame | Protocol debugging |
| `_audit.txt` | Security audit report | Documentation, compliance |

---

<div align="center">

> [!CAUTION]
> **For authorized security testing only.** Unauthorized access to industrial control systems is illegal. Always obtain written permission before testing. The authors assume no liability for misuse.

<br/>

[![GitHub](https://img.shields.io/badge/Shadow7726-Profile-181717?style=for-the-badge&logo=github)](https://github.com/Shadow7726)
[![Stars](https://img.shields.io/github/stars/Shadow7726/ModbusPWN?style=for-the-badge&color=yellow)](https://github.com/Shadow7726/ModbusPWN/stargazers)
[![Forks](https://img.shields.io/github/forks/Shadow7726/ModbusPWN?style=for-the-badge&color=blue)](https://github.com/Shadow7726/ModbusPWN/network)

</div>
