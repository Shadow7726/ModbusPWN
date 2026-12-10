<div align="center">

<a href="https://github.com/Shadow7726/Modbus-Pentest-Toolkit">
  <img src=".github/banner.svg" alt="ModbusPWN Banner" width="100%"/>
</a>

<br/>
<br/>

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge&logo=opensourceinitiative&logoColor=white)](LICENSE)
[![Modbus](https://img.shields.io/badge/Modbus-TCP%20%7C%20RTU-ee5a24?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZD0iTTMgM2gxOHYxOEgzeiIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiLz48cGF0aCBkPSJNNyA3aDEwdjEwSDd6IiBmaWxsPSIjZmZmIiBvcGFjaXR5PSIuMyIvPjwvc3ZnPg==)](https://modbus.org)
[![Platform](https://img.shields.io/badge/Platform-Kali%20%7C%20Linux-557C94?style=for-the-badge&logo=kalilinux&logoColor=white)](#installation)
[![ICS](https://img.shields.io/badge/ICS%2FSCADA-Security-critical?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZD0iTTEyIDJMNCAxOGgxNnoiIGZpbGw9IiNmZmYiLz48L3N2Zz4=&color=dc3545)](#legal-disclaimer)

[![MITRE ATT&CK](https://img.shields.io/badge/MITRE%20ATT%26CK-ICS-blue?style=flat-square&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PGNpcmNsZSBjeD0iMTIiIGN5PSIxMiIgcj0iMTAiIGZpbGw9Im5vbmUiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSIyIi8+PC9zdmc+)](https://attack.mitre.org/techniques/ics/)
[![CVEs](https://img.shields.io/badge/CVEs-30%2B%20Documented-orange?style=flat-square)](#vulnerability-database)
[![Modules](https://img.shields.io/badge/Attack%20Modules-10-red?style=flat-square)](#-modbuspwn--attack-framework)
[![pymodbus](https://img.shields.io/badge/pymodbus-3.6%2B-00979D?style=flat-square)](https://pypi.org/project/pymodbus/)
[![scapy](https://img.shields.io/badge/scapy-2.5%2B-2C2D72?style=flat-square)](https://scapy.net/)

<br/>

**The most comprehensive open-source Modbus security research toolkit.**<br/>
Protocol documentation · Vulnerability database · Automated attack framework · Pentest methodology

<br/>

[Get Started](#-quick-start) · [Documentation](#-documentation) · [Attack Scripts](#-modbuspwn--attack-framework) · [CVE Database](#vulnerability-database) · [Pentest Plan](#pentest-methodology)

<br/>

---

</div>

<br/>

## Overview

This repository provides everything needed for authorized Modbus security assessments — from understanding the protocol to exploiting its design flaws. Built for ICS/SCADA security researchers, pentesters, and red teamers.

<table>
<tr>
<td width="50%">

**What's Inside**

- Complete Modbus protocol reference (zero to expert)
- 30+ documented CVEs with exploitation details
- 10 automated attack modules (TCP + RTU serial)
- Centralized menu-driven pentest framework
- 7-phase pentest methodology with 25+ test cases
- MITRE ATT&CK ICS technique mappings
- Real-world ICS malware analysis

</td>
<td width="50%">

**Key Features**

- Dual-mode: Modbus TCP (Ethernet) + RTU (Serial RS-485)
- Every script works standalone AND via centralized menu
- Full CRC-16/Modbus implementation
- Session logging for all operations
- CSV export for register/coil dumps
- Serial-to-TCP bridge support (mbusd, socat, ser2net)

</td>
</tr>
</table>

<br/>

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/Shadow7726/Modbus-Pentest-Toolkit.git
cd Modbus-Pentest-Toolkit

# Install dependencies
cd "Modbus Pentest Scripts"
pip install -r requirements.txt

# Launch the framework
python3 modbuspwn.py

# Or run individual modules
python3 01_scanner.py --tcp 192.168.1.0/24
```

> **Serial users:** Add yourself to the `dialout` group for port access:
> ```bash
> sudo usermod -aG dialout $USER && newgrp dialout
> ```

<br/>

## 📚 Documentation

<table>
<tr>
<td align="center" width="25%">
<a href="MODBUS.md">
<img src="https://img.shields.io/badge/📖-Protocol_Reference-2ea043?style=for-the-badge" alt="Protocol Reference"/>
</a>
<br/><br/>
<b><a href="MODBUS.md">MODBUS.md</a></b>
<br/>
<sub>Complete protocol reference from zero knowledge to frame-level CRC calculation. Architecture, data model, function codes, and security analysis.</sub>
</td>
<td align="center" width="25%">
<a href="modbus-vulnerabilities-cve-reference.md">
<img src="https://img.shields.io/badge/🔓-CVE_Database-dc3545?style=for-the-badge" alt="CVE Database"/>
</a>
<br/><br/>
<b><a href="modbus-vulnerabilities-cve-reference.md">Vulnerabilities & CVEs</a></b>
<br/>
<sub>30+ CVEs, 10 protocol design flaws, MITRE ATT&CK ICS mappings, malware profiles (Industroyer, TRITON, PIPEDREAM, FrostyGoop).</sub>
</td>
<td align="center" width="25%">
<a href="modbus-pentest-tools-reference.md">
<img src="https://img.shields.io/badge/🛠️-Tools_Reference-58a6ff?style=for-the-badge" alt="Tools Reference"/>
</a>
<br/><br/>
<b><a href="modbus-pentest-tools-reference.md">Tools Reference</a></b>
<br/>
<sub>19-section guide covering pymodbus, Metasploit, Nmap, Scapy, boofuzz, Wireshark, hardware tools, serial config, and simulation.</sub>
</td>
<td align="center" width="25%">
<a href="modbus-rtu-serial-pentest.md">
<img src="https://img.shields.io/badge/📋-Pentest_Plan-e3b341?style=for-the-badge" alt="Pentest Plan"/>
</a>
<br/><br/>
<b><a href="modbus-rtu-serial-pentest.md">Pentest Methodology</a></b>
<br/>
<sub>7-phase pentest plan with 25+ test cases, ready-to-run scripts, and reporting template for professional assessments.</sub>
</td>
</tr>
</table>

<br/>

## ⚔️ ModbusPWN — Attack Framework

Centralized terminal tool with **10 attack modules**. Every module works standalone via CLI or through the interactive menu.

```
╔══════════════════════════════════════════════════════════╗
║                 MODBUSPWN v1.0                           ║
║          Modbus Protocol Pentest Framework                ║
╚══════════════════════════════════════════════════════════╝

  [1]  Scanning & Discovery        [6]  Denial of Service
  [2]  Baud Rate Detection         [7]  Protocol Fuzzing
  [3]  Information Gathering       [8]  Man-in-the-Middle
  [4]  Register/Coil Read & Dump   [9]  Capture & Replay
  [5]  Write Operations            [10] Known Exploits
```

### Attack Modules

| Module | Script | Capabilities | MITRE |
|:-------|:-------|:-------------|:-----:|
| **🔍 Scanner** | [`01_scanner.py`](Modbus%20Pentest%20Scripts/01_scanner.py) | TCP port scan, UID enumeration (1-247), FC17 Report Slave ID, MEI Device ID, broadcast probe | [T0846](https://attack.mitre.org/techniques/T0846/) |
| **📡 Baudrate** | [`02_baudrate.py`](Modbus%20Pentest%20Scripts/02_baudrate.py) | Active detection (FC03 + CRC validation), passive ASCII scoring, frame detection | — |
| **📊 Info Gather** | [`03_info_gather.py`](Modbus%20Pentest%20Scripts/03_info_gather.py) | FC enumeration (1-127), register mapping, diagnostics enum, device profiling | [T0802](https://attack.mitre.org/techniques/T0802/) |
| **📖 Reader** | [`04_reader.py`](Modbus%20Pentest%20Scripts/04_reader.py) | Full 4-table dump to CSV, live monitor, differential snapshots | [T0801](https://attack.mitre.org/techniques/T0801/) |
| **✏️ Writer** | [`05_writer.py`](Modbus%20Pentest%20Scripts/05_writer.py) | FC05/06/15/16/22/23, batch CSV write, bit flip, mass coil toggle | [T0855](https://attack.mitre.org/techniques/T0855/) |
| **💥 DoS** | [`06_dos.py`](Modbus%20Pentest%20Scripts/06_dos.py) | Request flood, broadcast storm, malformed frames, conn exhaust, force listen-only | [T0814](https://attack.mitre.org/techniques/T0814/) |
| **🧬 Fuzzer** | [`07_fuzzer.py`](Modbus%20Pentest%20Scripts/07_fuzzer.py) | 256 FC fuzz, boundary values, PDU length mutation, CRC manipulation | — |
| **🕵️ MitM** | [`08_mitm.py`](Modbus%20Pentest%20Scripts/08_mitm.py) | TCP/serial proxy, register/coil value injection, selective packet drop | [T0830](https://attack.mitre.org/techniques/T0830/) |
| **🔁 Replay** | [`09_replay.py`](Modbus%20Pentest%20Scripts/09_replay.py) | Capture TCP/RTU traffic, parse & display frames, replay with timing | [T0833](https://attack.mitre.org/techniques/T0833/) |
| **💀 Exploit** | [`10_exploit.py`](Modbus%20Pentest%20Scripts/10_exploit.py) | Disable slave, clear diagnostics, PLC stop/run, setpoint attack, coil bomb, historian poisoning | [T0831](https://attack.mitre.org/techniques/T0831/) |

### Usage Examples

<details>
<summary><b>🔍 Scanning & Discovery</b></summary>

```bash
# Scan a subnet for Modbus TCP devices
python3 01_scanner.py --tcp 192.168.1.0/24

# Enumerate Unit IDs on a known host
python3 01_scanner.py --tcp 192.168.1.100 --uid-scan

# RTU serial UID scan
python3 01_scanner.py --rtu /dev/ttyUSB0 --baud 9600 --uid-scan
```
</details>

<details>
<summary><b>📡 Baud Rate Detection</b></summary>

```bash
# Active detection — sends FC03 at every baud/parity combo
python3 02_baudrate.py /dev/ttyUSB0 --mode active

# Passive detection — listens and scores traffic
python3 02_baudrate.py /dev/ttyUSB0 --mode passive --timeout 30
```
</details>

<details>
<summary><b>📊 Full Enumeration</b></summary>

```bash
# Run all info gathering modules
python3 03_info_gather.py --tcp 192.168.1.100 -u 1 --all

# Dump all registers and coils to CSV
python3 04_reader.py --tcp 192.168.1.100 -u 1 --dump-all

# Monitor register changes in real time
python3 04_reader.py --tcp 192.168.1.100 -u 1 --monitor --regs 0-100
```
</details>

<details>
<summary><b>💥 Attack Operations</b></summary>

```bash
# Write attack — modify holding registers
python3 05_writer.py --tcp 192.168.1.100 -u 1 --write-reg 100 9999

# DoS — flood test at 500 req/sec
python3 06_dos.py --tcp 192.168.1.100 -u 1 --flood --rate 500

# Fuzzing — test all function codes
python3 07_fuzzer.py --tcp 192.168.1.100 -u 1 --all --rounds 200

# MitM proxy with value injection
python3 08_mitm.py --tcp-proxy --listen 5020 --target 192.168.1.100:502 --inject-reg 100:9999

# Capture and replay
python3 09_replay.py --tcp 192.168.1.100 --capture --duration 60 -o capture.json
python3 09_replay.py --tcp 192.168.1.100 --replay capture.json

# Non-destructive recon using exploit module
python3 10_exploit.py --tcp 192.168.1.100 -u 1 --recon
```
</details>

<details>
<summary><b>🖥️ Centralized Menu (modbuspwn.py)</b></summary>

```bash
# Launch with TCP target
python3 modbuspwn.py --tcp 192.168.1.100 -u 1

# Launch with RTU serial target
python3 modbuspwn.py --rtu /dev/ttyUSB0 --baud 9600 -u 1

# Launch with serial-to-TCP bridge
python3 modbuspwn.py --bridge /dev/ttyUSB0 --baud 9600 --bridge-port 5020
```
</details>

<br/>

## 📋 Pentest Workflow

```
 ┌────────────────────────────────────────────────────────────────┐
 │                     MODBUS PENTEST FLOW                        │
 ├────────────────────────────────────────────────────────────────┤
 │                                                                │
 │  Phase 1 ▸ RECONNAISSANCE                                     │
 │  ├── 01_scanner.py    → Find devices, enumerate Unit IDs      │
 │  ├── 02_baudrate.py   → Detect serial parameters (if RTU)     │
 │  └── 03_info_gather   → FC enum, register map, device ID      │
 │                                                                │
 │  Phase 2 ▸ DATA EXTRACTION                                    │
 │  ├── 04_reader.py     → Full register dump to CSV             │
 │  └── 04_reader.py     → Monitor live values, diff snapshot    │
 │                                                                │
 │  Phase 3 ▸ VULNERABILITY ASSESSMENT                           │
 │  ├── 07_fuzzer.py     → Find crashes, bad input handling      │
 │  └── 10_exploit.py    → Check write access, diag access       │
 │                                                                │
 │  Phase 4 ▸ EXPLOITATION                                       │
 │  ├── 05_writer.py     → Modify registers/coils                │
 │  ├── 10_exploit.py    → Run exploit patterns                  │
 │  └── 06_dos.py        → Stress test resilience                │
 │                                                                │
 │  Phase 5 ▸ ADVANCED                                           │
 │  ├── 08_mitm.py       → Intercept and modify traffic          │
 │  └── 09_replay.py     → Record and replay sessions            │
 │                                                                │
 └────────────────────────────────────────────────────────────────┘
```

<br/>

## Vulnerability Database

The [CVE reference](modbus-vulnerabilities-cve-reference.md) covers:

| Category | Count | Highlights |
|:---------|:-----:|:-----------|
| Schneider Modicon CVEs | 10+ | RCE, auth bypass, DoS on M340/Quantum/Premium |
| libmodbus CVEs | 5+ | Buffer overflows, heap OOB reads |
| Other Vendor CVEs | 15+ | Wago, Rockwell, OpenPLC, Siemens |
| Protocol Design Flaws | 10 | PV-01 through PV-10 (structural, unfixable) |
| MITRE ATT&CK ICS | 15 | Mapped to framework techniques |
| ICS Malware Profiles | 4 | Industroyer, TRITON, PIPEDREAM, FrostyGoop |
| Remediation Items | 14 | Prioritized P1–P14 with owner assignments |

<br/>

## Why Modbus Has Zero Security

<table>
<tr>
<td>

| Security Property | Status |
|:------------------|:------:|
| Authentication | ❌ None |
| Authorization | ❌ None |
| Encryption | ❌ None |
| Integrity | ⚠️ CRC only (error detection, not security) |
| Replay Protection | ❌ None |
| Session Management | ❌ None |

</td>
<td>

> **Any device on the network or bus can read and write any register on any slave.**
>
> That's the fundamental vulnerability everything else builds on. The protocol was designed in 1979 for isolated serial networks — it was never meant to be secure, and bolting security on top is the only option.

</td>
</tr>
</table>

<br/>

## Serial vs TCP — Know the Difference

| | Modbus RTU (Serial) | Modbus TCP (Ethernet) |
|:-|:-------------------|:----------------------|
| **Physical** | RS-485 / RS-232 wire | Ethernet cable |
| **Addressing** | Unit ID 1-247 on shared bus | IP:port + Unit ID |
| **Has an IP?** | No — requires USB adapter | Yes (port 502) |
| **Frame check** | CRC-16 (polynomial 0xA001) | TCP checksum |
| **Pentest tools** | pymodbus serial, modpoll -m rtu | Nmap, Metasploit, Shodan |
| **Bridge to TCP** | mbusd, socat, ser2net | N/A |

<br/>

## 📂 Repository Structure

```
Modbus-Pentest-Toolkit/
│
├── 📄 README.md                               ← You are here
├── 📖 MODBUS.md                               ← Complete protocol reference
├── 🔓 modbus-vulnerabilities-cve-reference.md  ← CVEs, ATT&CK, malware analysis
├── 🛠️ modbus-pentest-tools-reference.md        ← 19-section tool deep dive
├── 📋 modbus-rtu-serial-pentest.md             ← 7-phase pentest methodology
├── 📡 modbus_baudrate_detect.py                ← Standalone baud rate detector
│
├── ⚔️ Modbus Pentest Scripts/                  ← ModbusPWN attack framework
│   ├── modbuspwn.py                            ← Centralized menu-driven tool
│   ├── 01_scanner.py → 10_exploit.py           ← 10 standalone attack modules
│   ├── utils.py                                ← Shared utilities (CRC, frames)
│   ├── requirements.txt                        ← Python dependencies
│   └── README.md                               ← Scripts documentation
│
└── .github/
    └── banner.svg                              ← Repository banner
```

<br/>

## Installation

<details>
<summary><b>Prerequisites</b></summary>

- Python 3.8+
- pip
- Linux recommended (Kali Linux ideal)
- For serial (RTU): USB-to-RS485 adapter (`/dev/ttyUSB0`)

</details>

```bash
# Clone
git clone https://github.com/Shadow7726/Modbus-Pentest-Toolkit.git
cd Modbus-Pentest-Toolkit

# Install Python dependencies
cd "Modbus Pentest Scripts"
pip install -r requirements.txt

# Serial port permissions (Linux)
sudo usermod -aG dialout $USER

# Launch
python3 modbuspwn.py
```

<details>
<summary><b>Full Kali Setup (all tools)</b></summary>

```bash
# Core Python libraries
pip install pymodbus pyserial scapy cryptography

# Modbus CLI tools
sudo apt install -y nmap wireshark socat minicom picocom screen

# Modpoll (standalone binary)
wget https://www.modbusdriver.com/downloads/modpoll.tgz
tar xzf modpoll.tgz && sudo cp modpoll/linux_x86-64/modpoll /usr/local/bin/

# Serial-to-TCP bridge
pip install mbusd
# Or build from source: https://github.com/3cky/mbusd

# Metasploit modules (pre-installed on Kali)
msfconsole -q -x "search modbus; exit"
```
</details>

<br/>

## References

| Resource | Description |
|:---------|:------------|
| [Modbus Application Protocol V1.1b3](https://modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf) | Official protocol specification |
| [Modbus over Serial Line V1.02](https://modbus.org/docs/Modbus_over_serial_line_V1_02.pdf) | RTU/ASCII serial specification |
| [MITRE ATT&CK for ICS](https://attack.mitre.org/techniques/ics/) | ICS technique framework |
| [CISA ICS Advisories](https://www.cisa.gov/news-events/ics-advisories) | Vendor vulnerability advisories |
| [NIST SP 800-82 Rev. 3](https://csrc.nist.gov/pubs/sp/800/82/r3/final) | Guide to ICS Security |

<br/>

## Legal Disclaimer

> [!CAUTION]
> This toolkit is intended **exclusively** for authorized security testing. Modbus controls physical processes — pumps, valves, motors, temperature controllers, power systems. **Unauthorized access can cause equipment damage, environmental harm, or endanger human life.**

- ✅ Authorized penetration testing with **written permission**
- ✅ Security research in **isolated lab environments**
- ✅ CTF competitions and educational purposes
- ✅ Defensive security assessment and hardening
- ❌ Unauthorized access to any control system
- ❌ Testing on production systems without explicit authorization

Unauthorized access to control systems violates computer fraud laws in most jurisdictions.

<br/>

<div align="center">

---

Made with ☠️ for the ICS security community

[![GitHub](https://img.shields.io/badge/GitHub-Shadow7726-181717?style=flat-square&logo=github)](https://github.com/Shadow7726)
[![Stars](https://img.shields.io/github/stars/Shadow7726/Modbus-Pentest-Toolkit?style=flat-square&color=e3b341&logo=github)](https://github.com/Shadow7726/Modbus-Pentest-Toolkit/stargazers)
[![Forks](https://img.shields.io/github/forks/Shadow7726/Modbus-Pentest-Toolkit?style=flat-square&color=58a6ff&logo=github)](https://github.com/Shadow7726/Modbus-Pentest-Toolkit/network/members)

</div>
