<![CDATA[<!-- ============================================================
     MODBUS PROTOCOL — COMPLETE REFERENCE FOR SECURITY PROFESSIONALS
     From zero knowledge to protocol-level mastery in one document
     ============================================================ -->

# 📡 MODBUS Protocol — The Complete Security Reference

> **Audience**: Security professionals who need to understand Modbus deeply —  
> from "what is this?" to "how do I break it?"  
> **Reading time**: ~45 min cover-to-cover · Use the TOC to jump around

---

## 📑 Table of Contents

| # | Section | What You'll Learn |
|---|---------|-------------------|
| 1 | [What Is Modbus?](#1--what-is-modbus) | History, purpose, why it matters |
| 2 | [Where You'll Find It](#2--where-youll-find-it) | Industries, devices, real-world context |
| 3 | [The Modbus Family](#3--the-modbus-family) | RTU vs ASCII vs TCP — when and why |
| 4 | [Architecture & Topology](#4--architecture--topology) | Master/slave, bus layout, addressing |
| 5 | [The Data Model](#5--the-data-model) | Coils, registers, the four tables |
| 6 | [Frame Structure — RTU](#6--frame-structure--rtu) | Byte-by-byte breakdown with diagrams |
| 7 | [Frame Structure — ASCII](#7--frame-structure--ascii) | Human-readable variant |
| 8 | [Frame Structure — TCP](#8--frame-structure--tcp) | MBAP header, TCP wrapping |
| 9 | [Function Codes — Complete Reference](#9--function-codes--complete-reference) | Every FC, what it does, byte layout |
| 10 | [Exception Responses](#10--exception-responses) | Error handling, exception codes |
| 11 | [Timing & Framing Rules](#11--timing--framing-rules) | Character/frame timing, silence gaps |
| 12 | [Physical Layer — RS-485](#12--physical-layer--rs-485) | Wiring, topology, electrical specs |
| 13 | [Physical Layer — RS-232](#13--physical-layer--rs-232) | Point-to-point, pinout, levels |
| 14 | [CRC-16 Calculation](#14--crc-16-calculation) | Algorithm, lookup table, implementation |
| 15 | [Security Analysis](#15--security-analysis) | Every weakness, by design |
| 16 | [Attack Surface Map](#16--attack-surface-map) | Threat model for each layer |
| 17 | [Real-World Vulnerabilities](#17--real-world-vulnerabilities) | CVEs, incidents, case studies |
| 18 | [Wireshark Decoding](#18--wireshark-decoding) | How to capture and read Modbus traffic |
| 19 | [Quick Reference Card](#19--quick-reference-card) | Cheat sheet for field use |

---

## 1 · What Is Modbus?

### The One-Paragraph Version

**Modbus** is a serial communication protocol published by **Modicon** (now Schneider Electric) in **1979** for use with their PLCs. It defines a simple request/response message format for reading and writing data in industrial devices. It became the **de facto standard** for industrial communication because it was **open, free, and dead simple**. Forty-five years later, it's still everywhere — and still has **zero built-in security**.

### Why Security People Must Know It

```
┌──────────────────────────────────────────────────────────────────┐
│  Modbus was designed in 1979.                                    │
│  There was no internet. No threat model. No adversary.           │
│                                                                  │
│  It has:                                                         │
│    ✗ No authentication                                           │
│    ✗ No encryption                                               │
│    ✗ No integrity protection (CRC is for noise, not attackers)   │
│    ✗ No session management                                       │
│    ✗ No access control                                           │
│    ✗ No replay protection                                        │
│                                                                  │
│  It controls:                                                    │
│    ✓ Power grids          ✓ Water treatment plants               │
│    ✓ Manufacturing lines  ✓ HVAC systems                         │
│    ✓ Transport refrigeration  ✓ Building automation              │
│    ✓ Oil & gas pipelines  ✓ Nuclear facility auxiliaries         │
└──────────────────────────────────────────────────────────────────┘
```

### Timeline

| Year | Event |
|------|-------|
| 1979 | Modicon publishes Modbus for PLC communication |
| 1979 | Modbus RTU and ASCII defined (serial) |
| 1996 | Modbus/TCP introduced (Ethernet) |
| 2004 | Modbus Organization formed (modbus.org) |
| 2004 | Protocol specification made publicly available |
| 2007 | Schneider Electric transfers specs to Modbus Organization |
| 2012+ | ICS-CERT advisories begin citing Modbus vulnerabilities |
| Today | Estimated **10+ million** devices speaking Modbus worldwide |

---

## 2 · Where You'll Find It

### Industries

| Industry | Modbus Use | Example Devices |
|----------|-----------|-----------------|
| **Energy / Power** | Generator control, grid monitoring, smart meters | ABB REF615, SEL-751, Schneider PM5xxx |
| **Water / Wastewater** | Pump control, flow measurement, chemical dosing | Various PLCs, flow meters, level sensors |
| **Oil & Gas** | Wellhead monitoring, pipeline SCADA, tank gauging | ROC800, FloBoss, Enron Modbus variants |
| **Manufacturing** | Motor drives, robot controllers, process instruments | Siemens VFDs, Allen-Bradley, Yokogawa |
| **HVAC / BMS** | Chiller control, AHU, VAV boxes, thermostats | Carrier, Trane, Johnson Controls |
| **Transport Refrigeration** | Reefer unit control, diagnostics, data logging | ThermoKing, Carrier Transicold |
| **Building Automation** | Lighting, access control, fire systems | BACnet/Modbus gateways, DDC controllers |
| **Renewable Energy** | Solar inverters, wind turbine controllers, battery BMS | SMA, Fronius, Vestas |

### How Technicians Use It

```
  Technician Laptop                          Target Device
  ┌─────────────┐                           ┌─────────────┐
  │  WinTrac     │    RS-232 / RS-485       │  Controller  │
  │  MODScan     │◄──────────────────────►  │  PLC / RTU   │
  │  CAS Scanner │    Service Cable          │  HMI / Drive │
  │  Vendor Tool │                           │              │
  └─────────────┘                           └─────────────┘
       │                                          │
       │  Typical operations:                     │
       │  • Download data logs                    │
       │  • Read sensor values                    │
       │  • Change setpoints                      │
       │  • Update firmware                       │
       │  • Configure alarms                      │
       │  • Calibrate sensors                     │
       └──────────────────────────────────────────┘
```

---

## 3 · The Modbus Family

There are **three variants**. Same application layer, different transport.

```
                        ┌─────────────────────┐
                        │   Modbus Application │  ← Same for all three
                        │   Protocol (MBAP)    │
                        └─────────┬───────────┘
                ┌─────────────────┼─────────────────┐
                ▼                 ▼                  ▼
        ┌──────────────┐ ┌──────────────┐  ┌──────────────┐
        │  Modbus RTU  │ │ Modbus ASCII │  │  Modbus TCP  │
        │  (Serial)    │ │  (Serial)    │  │  (Ethernet)  │
        └──────┬───────┘ └──────┬───────┘  └──────┬───────┘
               ▼                ▼                  ▼
        ┌──────────────┐ ┌──────────────┐  ┌──────────────┐
        │  RS-485      │ │  RS-485      │  │  TCP/IP      │
        │  RS-232      │ │  RS-232      │  │  Port 502    │
        └──────────────┘ └──────────────┘  └──────────────┘
```

### Comparison

| Feature | RTU | ASCII | TCP |
|---------|-----|-------|-----|
| **Transport** | Serial (RS-485/232) | Serial (RS-485/232) | Ethernet (TCP/IP) |
| **Encoding** | Binary | ASCII hex (2 chars/byte) | Binary |
| **Error Check** | CRC-16 | LRC (Longitudinal Redundancy Check) | TCP checksum (CRC optional) |
| **Frame Delimiter** | 3.5 character silence | `:` start, `CR LF` end | MBAP header with length |
| **Efficiency** | High (compact) | Low (2× data size) | High |
| **Max Devices** | 247 on one bus | 247 on one bus | Unlimited (IP addressing) |
| **Speed** | Up to 115200 baud | Up to 115200 baud | 10/100/1000 Mbps |
| **Distance** | RS-485: up to 1200m | RS-485: up to 1200m | Standard Ethernet |
| **Typical Use** | Field devices, PLCs | Legacy, modem links | SCADA, modern systems |
| **In the Wild** | ██████████ 60% | ██ 5% | ███████ 35% |

> **For security work**: RTU is the most common serial variant. If someone says "Modbus" without qualification, they usually mean **Modbus RTU**.

---

## 4 · Architecture & Topology

### Master / Slave Model

```
  ┌─────────────────────────────────────────────────────────┐
  │                                                         │
  │   MASTER (Client)              SLAVE (Server)           │
  │   ┌───────────┐               ┌───────────┐            │
  │   │           │── Request ──► │           │            │
  │   │  Initiates│               │  Responds │            │
  │   │  all comms│◄── Response ──│  to master│            │
  │   │           │               │           │            │
  │   └───────────┘               └───────────┘            │
  │                                                         │
  │   Rules:                                                │
  │   • Only ONE master on the bus at a time                │
  │   • Slaves NEVER initiate communication                 │
  │   • Slaves ONLY respond when addressed                  │
  │   • Broadcast (UID 0): all slaves act, none respond     │
  │                                                         │
  └─────────────────────────────────────────────────────────┘
```

### Bus Topology (RS-485 Multi-Drop)

```
   Master            Slave 1         Slave 2         Slave 3
   UID: N/A          UID: 1          UID: 2          UID: 3
   ┌──────┐         ┌──────┐       ┌──────┐       ┌──────┐
   │      │         │      │       │      │       │      │
   │      ├─A───┬───┤  A   ├───┬───┤  A   ├───┬───┤  A   ├──┤
   │      │     │   │      │   │   │      │   │   │      │  ┤ 120Ω
   │      ├─B───┴───┤  B   ├───┴───┤  B   ├───┴───┤  B   ├──┤
   │      │         │      │       │      │       │      │
   │      ├─GND─────┤  GND ├───────┤  GND ├───────┤  GND ├──
   └──────┘         └──────┘       └──────┘       └──────┘
      │                                                 │
    120Ω                                              120Ω
   (term.)                                           (term.)

   ◄─────────────── Up to 1200 meters ─────────────────►
   ◄─────────────── Up to 247 slaves  ─────────────────►
```

### Addressing

| Address | Purpose | Response Expected? |
|---------|---------|-------------------|
| **0** | Broadcast — all slaves execute | **No** (no slave responds) |
| **1–247** | Individual slave addresses | **Yes** (addressed slave responds) |
| **248–255** | Reserved | — |

> **Security note**: There is no source address. The master has no address. Any device on the bus can claim to be the master. Slaves cannot distinguish between a legitimate master and an attacker.

---

## 5 · The Data Model

Modbus organizes device data into **four tables**. Think of them as four arrays in the device's memory.

### The Four Data Tables

```
┌─────────────────────────────────────────────────────────────────┐
│                     MODBUS DATA MODEL                           │
├──────────────────┬──────────┬──────────┬──────────┬─────────────┤
│  Table           │  Type    │  Access  │  Size    │  Address    │
│                  │          │          │          │  Range      │
├──────────────────┼──────────┼──────────┼──────────┼─────────────┤
│  Discrete Inputs │  1 bit   │  Read    │  1 bit   │  0–65535    │
│  (DI)            │  Boolean │  Only    │  per pt  │  (10001–)   │
├──────────────────┼──────────┼──────────┼──────────┼─────────────┤
│  Coils           │  1 bit   │  Read /  │  1 bit   │  0–65535    │
│  (DO)            │  Boolean │  Write   │  per pt  │  (00001–)   │
├──────────────────┼──────────┼──────────┼──────────┼─────────────┤
│  Input Registers │  16 bit  │  Read    │  2 bytes │  0–65535    │
│  (IR)            │  Word    │  Only    │  per reg │  (30001–)   │
├──────────────────┼──────────┼──────────┼──────────┼─────────────┤
│  Holding         │  16 bit  │  Read /  │  2 bytes │  0–65535    │
│  Registers (HR)  │  Word    │  Write   │  per reg │  (40001–)   │
└──────────────────┴──────────┴──────────┴──────────┴─────────────┘
```

### Visual Analogy

```
  DISCRETE INPUTS (Read-Only Bits)        COILS (Read/Write Bits)
  ┌─┬─┬─┬─┬─┬─┬─┬─┬─┬─┬─┬─┐            ┌─┬─┬─┬─┬─┬─┬─┬─┬─┬─┬─┬─┐
  │1│0│1│1│0│0│1│0│1│1│0│1│            │0│1│1│0│1│0│0│1│0│1│1│0│
  └─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┘            └─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┘
  Switches, sensors, status               Relays, actuators, outputs
  "Is the door open?" (read)              "Turn on the pump" (write)

  INPUT REGISTERS (Read-Only Words)       HOLDING REGISTERS (Read/Write Words)
  ┌──────┬──────┬──────┬──────┐           ┌──────┬──────┬──────┬──────┐
  │0x0105│0x0032│0x00C8│0x0000│           │0x0019│0x0DAC│0x1388│0x0064│
  └──────┴──────┴──────┴──────┘           └──────┴──────┴──────┴──────┘
  Temperature, pressure, flow              Setpoints, thresholds, config
  "What is the current temp?" (read)       "Set target temp to 25°C" (write)
```

### Modicon Address Notation (Legacy)

You'll see this in vendor documentation — it's a 5/6-digit number scheme:

| Modicon Address | Data Table | Protocol Address | Function Codes |
|-----------------|-----------|-----------------|----------------|
| **00001–09999** | Coils | 0x0000–0x270E | FC 01, 05, 15 |
| **10001–19999** | Discrete Inputs | 0x0000–0x270E | FC 02 |
| **30001–39999** | Input Registers | 0x0000–0x270E | FC 04 |
| **40001–49999** | Holding Registers | 0x0000–0x270E | FC 03, 06, 16 |

> **Example**: Modicon address **40100** = Holding Register at protocol address **99** (0x0063).  
> The leading digit selects the table; subtract the base and subtract 1 for the wire address.

### How 16-Bit Registers Store Larger Values

A single register is 16 bits (0–65535). Larger values use **multiple consecutive registers**:

```
  32-bit Integer or Float (IEEE 754):
  ┌───────────────┬───────────────┐
  │  Register N   │  Register N+1 │
  │  (High Word)  │  (Low Word)   │
  └───────────────┴───────────────┘

  64-bit Double or Long:
  ┌───────────────┬───────────────┬───────────────┬───────────────┐
  │  Register N   │  Register N+1 │  Register N+2 │  Register N+3 │
  └───────────────┴───────────────┴───────────────┴───────────────┘

  String (ASCII):
  ┌───────────────┬───────────────┬───────────────┐
  │  Reg N        │  Reg N+1      │  Reg N+2      │
  │  'H' │ 'e'   │  'l' │ 'l'   │  'o' │ 0x00   │
  └───────────────┴───────────────┴───────────────┘

  ⚠ BYTE ORDER VARIES BY VENDOR:
  • Big-endian (AB CD)       — Modbus standard
  • Little-endian (CD AB)    — some vendors
  • Mid-big (BA DC)          — "word-swapped"
  • Mid-little (DC BA)       — some Allen-Bradley
```

> **Security note**: Byte order inconsistency means your tools might misinterpret values. Always verify with the vendor's documentation or by reading known values.

---

## 6 · Frame Structure — RTU

This is the most important section for understanding what's on the wire.

### RTU Frame Format

```
  ┌─────────────────────────── Modbus RTU Frame ──────────────────────────┐
  │                                                                       │
  │  ┌─────────┬───────────────┬──────────────────────┬─────────────────┐ │
  │  │ Slave   │  Function     │       Data           │    CRC-16       │ │
  │  │ Address │  Code         │    (variable)        │   (Modbus)      │ │
  │  │         │               │                      │                 │ │
  │  │ 1 byte  │  1 byte       │   0–252 bytes        │   2 bytes       │ │
  │  │         │               │                      │   (Low, High)   │ │
  │  └─────────┴───────────────┴──────────────────────┴─────────────────┘ │
  │  ◄─────────────── Max 256 bytes total (PDU = 253) ─────────────────► │
  │                                                                       │
  │  Preceded by: ≥ 3.5 character times of silence                        │
  │  Followed by: ≥ 3.5 character times of silence                        │
  └───────────────────────────────────────────────────────────────────────┘
```

### Byte-Level Walkthrough

Let's trace a real example: **Read 10 Holding Registers starting at address 0 from Slave 1**.

#### Request (Master → Slave)

```
  Byte:    [0]    [1]    [2]    [3]    [4]    [5]    [6]    [7]
  Hex:     01     03     00     00     00     0A     C5     CD
           ──     ──     ─────────     ─────────     ─────────
           │      │         │             │             │
           │      │         │             │             └─► CRC-16: 0xCDC5
           │      │         │             │                 (sent Low byte first!)
           │      │         │             │
           │      │         │             └─► Quantity: 0x000A = 10 registers
           │      │         │
           │      │         └─► Starting Address: 0x0000
           │      │
           │      └─► Function Code: 0x03 = Read Holding Registers
           │
           └─► Slave Address: 0x01 = Slave #1
```

#### Response (Slave → Master)

```
  Byte:    [0]    [1]    [2]    [3][4]  [5][6]  ... [21][22] [23]  [24]
  Hex:     01     03     14     00 64   00 C8   ... 03 E8    XX    XX
           ──     ──     ──     ─────   ─────       ─────    ─────────
           │      │      │       │       │            │          │
           │      │      │       │       │            │          └─► CRC-16
           │      │      │       │       │            │
           │      │      │       │       │            └─► Register 10: 0x03E8 = 1000
           │      │      │       │       │
           │      │      │       │       └─► Register 2: 0x00C8 = 200
           │      │      │       │
           │      │      │       └─► Register 1: 0x0064 = 100
           │      │      │
           │      │      └─► Byte Count: 0x14 = 20 bytes (10 regs × 2 bytes)
           │      │
           │      └─► Function Code: 0x03 (echoed back)
           │
           └─► Slave Address: 0x01 (echoed back)
```

### Request/Response Pairs for Common FCs

#### FC 01 — Read Coils

```
  REQUEST:  [UID] [01] [Addr Hi] [Addr Lo] [Qty Hi] [Qty Lo] [CRC Lo] [CRC Hi]
  RESPONSE: [UID] [01] [ByteCnt] [Coil Data ...                ] [CRC Lo] [CRC Hi]

  Coil data is packed as bits, LSB first:
  Coils 0-7:   bit0=Coil0, bit1=Coil1, ... bit7=Coil7
  Coils 8-15:  bit0=Coil8, bit1=Coil9, ...
```

#### FC 05 — Write Single Coil

```
  REQUEST:  [UID] [05] [Addr Hi] [Addr Lo] [Value Hi] [Value Lo] [CRC Lo] [CRC Hi]
  RESPONSE: exact echo of request

  Value: 0xFF00 = ON,  0x0000 = OFF  (all other values are illegal)
```

#### FC 06 — Write Single Register

```
  REQUEST:  [UID] [06] [Addr Hi] [Addr Lo] [Value Hi] [Value Lo] [CRC Lo] [CRC Hi]
  RESPONSE: exact echo of request
```

#### FC 16 — Write Multiple Registers

```
  REQUEST:  [UID] [10] [Addr Hi] [Addr Lo] [Qty Hi] [Qty Lo] [ByteCnt] [Data ...] [CRC]
  RESPONSE: [UID] [10] [Addr Hi] [Addr Lo] [Qty Hi] [Qty Lo] [CRC Lo] [CRC Hi]

  ByteCnt = Qty × 2
  Data = [Reg1 Hi] [Reg1 Lo] [Reg2 Hi] [Reg2 Lo] ...
```

---

## 7 · Frame Structure — ASCII

ASCII mode encodes each byte as **two ASCII hex characters**. Rarely used but you may encounter it on modem links or legacy systems.

### ASCII Frame Format

```
  ┌────────────────────────── Modbus ASCII Frame ─────────────────────────┐
  │                                                                       │
  │  ┌───┬─────────┬──────────────┬──────────────────┬─────┬─────┬─────┐ │
  │  │ : │  Slave  │  Function    │     Data          │ LRC │ CR  │ LF  │ │
  │  │   │  Addr   │  Code        │   (variable)      │     │     │     │ │
  │  │   │         │              │                    │     │     │     │ │
  │  │1ch│  2 char │  2 char      │  0–504 chars       │2 chr│ 0D  │ 0A │ │
  │  └───┴─────────┴──────────────┴──────────────────┴─────┴─────┴─────┘ │
  │                                                                       │
  │  Example (same request as RTU above):                                 │
  │  :0103000000OA F2 CR LF                                               │
  │  :  = start marker                                                    │
  │  01 = slave address (ASCII "01")                                      │
  │  03 = function code (ASCII "03")                                      │
  │  0000 = start address (ASCII "0000")                                  │
  │  000A = quantity (ASCII "000A")                                       │
  │  F2 = LRC checksum (ASCII "F2")                                       │
  │  CR LF = end marker                                                   │
  └───────────────────────────────────────────────────────────────────────┘
```

### LRC Calculation

```
LRC = Two's complement of (sum of all bytes from Address through last Data byte)
LRC = (-(0x01 + 0x03 + 0x00 + 0x00 + 0x00 + 0x0A)) & 0xFF
LRC = (-0x0E) & 0xFF = 0xF2
```

---

## 8 · Frame Structure — TCP

Modbus TCP wraps the same PDU in a **MBAP (Modbus Application Protocol) header** and sends it over TCP port **502**.

### MBAP Header + PDU

```
  ┌────────────────────────── Modbus TCP Packet ──────────────────────────┐
  │                                                                       │
  │  ┌─────────────────── MBAP Header ──────────────┬── PDU ───────────┐ │
  │  │                                                │                  │ │
  │  │ Transaction │ Protocol │ Length  │ Unit  │ FC  │   Data           │ │
  │  │ ID          │ ID       │         │ ID    │     │                  │ │
  │  │ 2 bytes     │ 2 bytes  │ 2 bytes │1 byte │1 by │  variable       │ │
  │  │             │ (0x0000) │         │       │     │                  │ │
  │  └─────────────┴──────────┴─────────┴───────┴─────┴──────────────────┘│
  │                                                                       │
  │  Key differences from RTU:                                            │
  │  • No CRC (TCP provides checksumming)                                 │
  │  • Transaction ID allows pipelining requests                          │
  │  • Protocol ID always 0x0000 for Modbus                               │
  │  • Length = number of bytes following (Unit ID + FC + Data)            │
  │  • Unit ID replaces Slave Address (for gateway routing)               │
  └───────────────────────────────────────────────────────────────────────┘
```

### TCP Example — Same Request

```
  Hex: 00 01  00 00  00 06  01  03  00 00  00 0A
       ─────  ─────  ─────  ──  ──  ─────  ─────
         │      │      │     │   │    │      │
         │      │      │     │   │    │      └─► Quantity: 10
         │      │      │     │   │    └─► Start Address: 0
         │      │      │     │   └─► FC: Read Holding Registers
         │      │      │     └─► Unit ID: 1
         │      │      └─► Length: 6 bytes follow
         │      └─► Protocol ID: 0x0000 (Modbus)
         └─► Transaction ID: 0x0001
```

---

## 9 · Function Codes — Complete Reference

### Standard Function Codes

| FC (Dec) | FC (Hex) | Name | Access | Data Table | Max Quantity |
|----------|----------|------|--------|-----------|-------------|
| **1** | 0x01 | Read Coils | Read | Coils | 2000 coils |
| **2** | 0x02 | Read Discrete Inputs | Read | Discrete Inputs | 2000 inputs |
| **3** | 0x03 | Read Holding Registers | Read | Holding Registers | 125 registers |
| **4** | 0x04 | Read Input Registers | Read | Input Registers | 125 registers |
| **5** | 0x05 | Write Single Coil | Write | Coils | 1 coil |
| **6** | 0x06 | Write Single Register | Write | Holding Registers | 1 register |
| **7** | 0x07 | Read Exception Status | Read | — | 8 status bits |
| **8** | 0x08 | Diagnostics | R/W | — | (sub-functions) |
| **11** | 0x0B | Get Comm Event Counter | Read | — | Status + count |
| **12** | 0x0C | Get Comm Event Log | Read | — | Status + events |
| **15** | 0x0F | Write Multiple Coils | Write | Coils | 1968 coils |
| **16** | 0x10 | Write Multiple Registers | Write | Holding Registers | 123 registers |
| **17** | 0x11 | Report Slave ID | Read | — | Vendor-specific |
| **20** | 0x14 | Read File Record | Read | File | — |
| **21** | 0x15 | Write File Record | Write | File | — |
| **22** | 0x16 | Mask Write Register | R/W | Holding Registers | 1 register |
| **23** | 0x17 | Read/Write Multiple Registers | R/W | Holding Registers | R:125, W:121 |
| **24** | 0x18 | Read FIFO Queue | Read | Holding Registers | 31 registers |
| **43** | 0x2B | Encapsulated Interface Transport | Read | — | MEI types |

### Diagnostics Sub-Functions (FC 08)

| Sub-FC | Name | Description | ⚠ Risk |
|--------|------|-------------|--------|
| 0x0000 | Return Query Data | Echo test (loopback) | Low |
| 0x0001 | Restart Communications | Reset comms, optionally clear log | **HIGH** |
| 0x0002 | Return Diagnostic Register | Read diagnostics register | Low |
| 0x0003 | Change ASCII Input Delimiter | Modify ASCII mode delimiter | Medium |
| **0x0004** | **Force Listen Only Mode** | **Takes slave off the bus** | **CRITICAL** |
| 0x000A | Clear Counters | Reset all diagnostic counters | Medium |
| 0x000B | Return Bus Message Count | Total messages detected | Low |
| 0x000C | Return Bus Comm Error Count | CRC error count | Low |
| 0x000D | Return Bus Exception Error Count | Exception responses sent | Low |
| 0x000E | Return Slave Message Count | Messages addressed to this slave | Low |
| 0x000F | Return Slave No Response Count | No-response count | Low |
| 0x0010 | Return Slave NAK Count | NAK exception count | Low |
| 0x0011 | Return Slave Busy Count | Busy exception count | Low |
| 0x0012 | Return Bus Char Overrun Count | Overrun errors | Low |
| 0x0014 | Clear Overrun Counter | Reset overrun counter | Low |

### MEI Sub-Types (FC 43 / 0x2B)

| MEI Type | Name | Description |
|----------|------|-------------|
| **0x0E (14)** | **Read Device Identification** | Returns vendor, product, firmware version |

**Object IDs for MEI Type 14:**

| Object ID | Name | Category |
|-----------|------|----------|
| 0x00 | VendorName | Basic |
| 0x01 | ProductCode | Basic |
| 0x02 | MajorMinorRevision | Basic |
| 0x03 | VendorUrl | Regular |
| 0x04 | ProductName | Regular |
| 0x05 | ModelName | Regular |
| 0x06 | UserApplicationName | Extended |
| 0x80–0xFF | Vendor-specific objects | Extended |

### Vendor-Specific Function Codes (65–72, 100–110)

```
┌──────────────────────────────────────────────────────────────────┐
│  ⚠  VENDOR-SPECIFIC FUNCTION CODES                              │
│                                                                  │
│  FC 65–72:   User-defined (public range)                         │
│  FC 100–110: User-defined (public range)                         │
│                                                                  │
│  Common vendor uses:                                             │
│  • Firmware upload/download                                      │
│  • Proprietary diagnostics                                       │
│  • Service mode activation                                       │
│  • Memory read/write (direct address space access)               │
│  • Configuration backup/restore                                  │
│  • Data log download                                             │
│  • Calibration commands                                          │
│  • Factory reset                                                 │
│                                                                  │
│  These are the HIGHEST VALUE TARGETS in a pentest.               │
│  They are undocumented, often unprotected, and provide           │
│  capabilities far beyond standard register read/write.           │
└──────────────────────────────────────────────────────────────────┘
```

### Function Code Numbering — The Full Map

```
  0x01 ████████ Read Coils
  0x02 ████████ Read Discrete Inputs
  0x03 ████████ Read Holding Registers
  0x04 ████████ Read Input Registers
  0x05 ████████ Write Single Coil
  0x06 ████████ Write Single Register
  0x07 ████     Read Exception Status
  0x08 ████     Diagnostics (sub-functions)
  0x09 ░░░░     (reserved)
  0x0A ░░░░     (reserved)
  0x0B ████     Get Comm Event Counter
  0x0C ████     Get Comm Event Log
  0x0D ░░░░     (reserved)
  0x0E ░░░░     (reserved)
  0x0F ████████ Write Multiple Coils
  0x10 ████████ Write Multiple Registers
  0x11 ████     Report Slave ID
  0x14 ████     Read File Record
  0x15 ████     Write File Record
  0x16 ████     Mask Write Register
  0x17 ████     Read/Write Multiple Registers
  0x18 ████     Read FIFO Queue
  0x2B ████     Encapsulated Interface Transport
  ────────────────────────────────────
  0x41-0x48 ▓▓▓▓ VENDOR SPECIFIC (65–72)
  0x64-0x6E ▓▓▓▓ VENDOR SPECIFIC (100–110)
  ────────────────────────────────────
  0x80+          Exception response flag (FC + 0x80)
```

---

## 10 · Exception Responses

When a slave **cannot process a request**, it responds with an **exception**:

### Exception Frame Structure

```
  Normal Response:                     Exception Response:
  [UID] [FC]     [Data...] [CRC]      [UID] [FC+0x80] [Exception Code] [CRC]

  Example:
  Request:   01 03 00 00 00 0A C5 CD   (Read 10 regs from slave 1)
  Normal:    01 03 14 [data...] [CRC]   (FC 03 echoed, data follows)
  Exception: 01 83 02 C0 F1             (FC 83 = 03+80, code 02)
                  ──  ──
                  │   └─► Exception Code 02 = Illegal Data Address
                  └─► 0x83 = FC 0x03 + 0x80 (exception flag)
```

### Exception Code Reference

| Code | Name | Meaning | Security Insight |
|------|------|---------|-----------------|
| **0x01** | Illegal Function | FC not supported | **Function code enumeration signal** — not supported ≠ not exploitable elsewhere |
| **0x02** | Illegal Data Address | Address out of range | **Register map boundary signal** — tells you where valid ranges end |
| **0x03** | Illegal Data Value | Value not acceptable | **Input validation exists** — but only for this register/value combo |
| **0x04** | Slave Device Failure | Unrecoverable internal error | **Potential crash indicator** — log these during fuzzing |
| **0x05** | Acknowledge | Request accepted, processing | Long operations — slave busy |
| **0x06** | Slave Device Busy | Cannot process, try later | Potential race condition window |
| **0x08** | Memory Parity Error | File record parity failure | Internal memory corruption indicator |
| **0x0A** | Gateway Path Unavailable | Gateway routing failure | Gateway architecture exposed |
| **0x0B** | Gateway Target Failed | Downstream device unreachable | Network topology leakage |

> **For pentesters**: Exception codes are **information gold**. The difference between 0x01 (not supported) and 0x02 (supported but bad address) tells you exactly which function codes are implemented.

---

## 11 · Timing & Framing Rules

### RTU Timing (Critical for Fuzzing)

Modbus RTU uses **silence on the bus** to delimit frames — not start/stop bytes.

```
  ┌─────────────────────────────────────────────────────────────────┐
  │                                                                 │
  │   ≥3.5 chars    Frame bytes (no gap > 1.5 chars)    ≥3.5 chars │
  │   ◄────────►    ◄─────────────────────────────►    ◄────────►  │
  │   ░░░░░░░░░░    ████████████████████████████████    ░░░░░░░░░  │
  │   (silence)     [UID][FC][DATA...][CRC-Lo][CRC-Hi]  (silence)  │
  │                                                                 │
  │   Rules:                                                        │
  │   1. Frame STARTS after ≥ 3.5 character times of silence        │
  │   2. All bytes must arrive within 1.5 character times of each   │
  │      other (inter-character gap)                                │
  │   3. Frame ENDS when ≥ 3.5 character times of silence detected  │
  │   4. If inter-character gap > 1.5 chars → FRAME ERROR           │
  │                                                                 │
  └─────────────────────────────────────────────────────────────────┘
```

### Timing Calculations

```
  Character time = (Start + Data + Parity + Stop) / Baud Rate

  For 19200 baud, 8N1 (10 bits per character):
  ┌──────────────────────────────────────────────┐
  │  1 character  = 10 / 19200 = 0.521 ms        │
  │  1.5 chars    = 0.781 ms (max inter-char gap) │
  │  3.5 chars    = 1.823 ms (inter-frame silence) │
  └──────────────────────────────────────────────┘

  For 9600 baud, 8N1:
  ┌──────────────────────────────────────────────┐
  │  1 character  = 10 / 9600  = 1.042 ms        │
  │  1.5 chars    = 1.563 ms                      │
  │  3.5 chars    = 3.646 ms                      │
  └──────────────────────────────────────────────┘

  For baud ≥ 19200, the spec FIXES timing:
  ┌──────────────────────────────────────────────┐
  │  Inter-character timeout = 750 μs (fixed)     │
  │  Inter-frame silence     = 1750 μs (fixed)    │
  └──────────────────────────────────────────────┘
```

### Transaction Timing

```
  Master              Slave
    │                   │
    │── Request ──────► │
    │                   │ Processing time
    │                   │ (vendor-dependent,
    │                   │  typically 1–100ms)
    │◄── Response ──────│
    │                   │
    │  Turnaround delay │
    │  (master waits    │
    │   before next     │
    │   request)        │
    │                   │
    │── Next Request ──►│

  Timeouts:
  • Response timeout: typically 1000ms (configurable in master)
  • If no response → master retries or declares slave offline
  • Broadcast (UID 0): master waits a "turnaround delay" then continues
    (no response expected)
```

> **Security note**: Timing is a **fuzzing goldmine**. Many devices have state machine bugs when you violate timing rules — sending during the response window, splitting frames across the inter-character timeout, or flooding with zero inter-frame gaps.

---

## 12 · Physical Layer — RS-485

### Electrical Characteristics

```
  RS-485 Differential Signaling:
  ┌─────────────────────────────────────────────────────────────┐
  │                                                             │
  │  Voltage:                                                   │
  │    Logic 1: A < B  (B - A ≥ +200mV)                        │
  │    Logic 0: A > B  (B - A ≤ -200mV)                        │
  │                                                             │
  │  Driver output: ±1.5V to ±6V differential                  │
  │  Receiver threshold: ±200mV (very noise-resistant)          │
  │                                                             │
  │  A ──────────╲  ╱───────────── Logic 1                     │
  │               ╲╱                                            │
  │               ╱╲                                            │
  │  B ──────────╱  ╲───────────── Logic 0                     │
  │                                                             │
  └─────────────────────────────────────────────────────────────┘
```

### Wiring Configurations

```
  2-Wire Half-Duplex (Most Common for Modbus RTU):
  ┌──────────┐    ┌──────────┐    ┌──────────┐
  │ Master   │    │ Slave 1  │    │ Slave 2  │
  │   D+/B ──┼────┼── D+/B ──┼────┼── D+/B   │
  │   D-/A ──┼────┼── D-/A ──┼────┼── D-/A   │
  │   GND  ──┼────┼── GND  ──┼────┼── GND    │
  └──────────┘    └──────────┘    └──────────┘
       │                                │
     [120Ω]                           [120Ω]
   termination                      termination

  4-Wire Full-Duplex (Rare for Modbus):
  ┌──────────┐    ┌──────────┐
  │ Master   │    │ Slave    │
  │  TX+ ────┼────┼── RX+   │
  │  TX- ────┼────┼── RX-   │
  │  RX+ ────┼────┼── TX+   │
  │  RX- ────┼────┼── TX-   │
  │  GND ────┼────┼── GND   │
  └──────────┘    └──────────┘
```

### RS-485 Specifications

| Parameter | Value |
|-----------|-------|
| Max devices on bus | 32 (standard) / 256 (high-impedance) |
| Max cable length | 1200 m (4000 ft) at 100 kbps |
| Max data rate | 10 Mbps (at 12m) |
| Termination | 120Ω at each end of bus |
| Cable type | Shielded twisted pair (STP), 120Ω characteristic impedance |
| Bias resistors | Optional, 390Ω–750Ω to Vcc/GND for idle-state definition |
| Common-mode voltage | -7V to +12V |

### Physical Attack Points

```
  ┌───────────────────────────────────────────────────────────────┐
  │  PHYSICAL TAP POINTS                                          │
  │                                                               │
  │  1. Service port connector (DB9, RJ45, proprietary)           │
  │     → Direct connection, often easily accessible              │
  │                                                               │
  │  2. Terminal block wiring (screw terminals on devices)         │
  │     → Tap A/B/GND wires without disconnecting                 │
  │                                                               │
  │  3. Cable run between devices                                 │
  │     → Splice into twisted pair for passive monitoring          │
  │                                                               │
  │  4. Junction boxes / marshalling panels                       │
  │     → Convenient multi-device access                          │
  │                                                               │
  │  PASSIVE TAP (read-only):                                     │
  │  → Connect A/B/GND to USB-RS485 adapter in parallel           │
  │  → Bus sees minimal additional load                           │
  │  → No disruption to existing communication                    │
  │                                                               │
  │  ACTIVE INJECTION:                                            │
  │  → Connect adapter and transmit during bus idle periods        │
  │  → Half-duplex bus means collision possible                    │
  │  → Must respect bus turnaround timing                         │
  └───────────────────────────────────────────────────────────────┘
```

---

## 13 · Physical Layer — RS-232

### RS-232 Characteristics

```
  RS-232 Voltage Levels:
  ┌───────────────────────────────────┐
  │  Logic 1 (Mark):   -3V to -15V   │
  │  Logic 0 (Space):  +3V to +15V   │
  │  Invalid zone:     -3V to +3V    │
  └───────────────────────────────────┘

  Point-to-point only (1 master, 1 slave)
  Max distance: ~15 meters (50 ft)
  Max data rate: 115200 baud typical
```

### DB9 Pinout

```
  DB9 Male (DTE — PC side):

    Pin 1 ─── DCD (Data Carrier Detect)
    Pin 2 ─── RXD (Receive Data)        ◄── This is what you read
    Pin 3 ─── TXD (Transmit Data)       ──► This is what you send
    Pin 4 ─── DTR (Data Terminal Ready)
    Pin 5 ─── GND (Signal Ground)       ◄── ESSENTIAL
    Pin 6 ─── DSR (Data Set Ready)
    Pin 7 ─── RTS (Request to Send)
    Pin 8 ─── CTS (Clear to Send)
    Pin 9 ─── RI  (Ring Indicator)

  For Modbus, you typically need only: TXD (3), RXD (2), GND (5)
  Flow control pins (RTS/CTS/DTR/DSR) may be used for RS-485
  direction control in some adapters.

  Null Modem (crossover) for direct PC-to-device:
  ┌──────────┐         ┌──────────┐
  │ PC       │         │ Device   │
  │ TXD (3) ─┼────×────┼─ RXD (2) │
  │ RXD (2) ─┼────×────┼─ TXD (3) │
  │ GND (5) ─┼─────────┼─ GND (5) │
  └──────────┘         └──────────┘
```

---

## 14 · CRC-16 Calculation

### Algorithm

The CRC-16 used in Modbus RTU is **CRC-16/MODBUS** (also called CRC-16/IBM):

```
  Polynomial:  0xA001 (bit-reversed of 0x8005)
  Initial:     0xFFFF
  Input:       All bytes from Address through last Data byte
  Output:      2 bytes, appended LOW byte first, then HIGH byte

  ⚠ NOTE: CRC is sent LOW BYTE FIRST (little-endian)
  This trips people up — a CRC of 0xCDC5 is sent as [C5] [CD]
```

### Step-by-Step Algorithm

```
  1. Initialize CRC register = 0xFFFF
  2. For each byte in the message (Address through last Data byte):
     a. XOR the byte with the low byte of CRC register
     b. For each of 8 bits:
        - If LSB of CRC is 1: shift CRC right by 1, XOR with 0xA001
        - If LSB of CRC is 0: shift CRC right by 1
  3. Final CRC register value = CRC-16
  4. Append: CRC low byte, then CRC high byte
```

### Python Implementation

```python
def crc16_modbus(data: bytes) -> bytes:
    """Calculate Modbus CRC-16 and return as 2 bytes (low, high)."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 0x0001:
                crc = (crc >> 1) ^ 0xA001
            else:
                crc >>= 1
    return bytes([crc & 0xFF, (crc >> 8) & 0xFF])

# Example: Slave 1, FC 03, Addr 0x0000, Qty 0x000A
msg = bytes([0x01, 0x03, 0x00, 0x00, 0x00, 0x0A])
crc = crc16_modbus(msg)
print(f"CRC: {crc.hex()}")  # → c5cd
# Full frame: 01 03 00 00 00 0A C5 CD
```

> **Security note**: CRC-16 detects **accidental corruption** (noise, interference). It is NOT a security measure. An attacker who can read the bus can calculate valid CRCs for injected frames. CRC provides **zero protection** against intentional modification.

---

## 15 · Security Analysis

### Design-Level Weaknesses

```
┌──────────────────────────────────────────────────────────────────────┐
│                   MODBUS SECURITY POSTURE                             │
│                                                                      │
│  ┌────────────────────┐                                              │
│  │ AUTHENTICATION     │  ✗ NONE                                      │
│  │                    │  Any device on the bus can send any command.  │
│  │                    │  No identity verification. No passwords.     │
│  │                    │  No certificates. No tokens.                 │
│  └────────────────────┘                                              │
│                                                                      │
│  ┌────────────────────┐                                              │
│  │ AUTHORIZATION      │  ✗ NONE                                      │
│  │                    │  Every device can read and write everything.  │
│  │                    │  No role-based access. No permissions.        │
│  │                    │  Broadcast writes affect ALL devices.         │
│  └────────────────────┘                                              │
│                                                                      │
│  ┌────────────────────┐                                              │
│  │ ENCRYPTION         │  ✗ NONE                                      │
│  │                    │  All data transmitted in cleartext.           │
│  │                    │  Passive tap reads everything.                │
│  │                    │  Sensor data, setpoints, firmware — all       │
│  │                    │  visible to anyone on the wire.               │
│  └────────────────────┘                                              │
│                                                                      │
│  ┌────────────────────┐                                              │
│  │ INTEGRITY          │  ✗ CRC ONLY (noise detection)                │
│  │                    │  CRC-16 detects bit errors from noise.        │
│  │                    │  Attacker recalculates valid CRC trivially.   │
│  │                    │  No HMAC. No digital signatures.              │
│  └────────────────────┘                                              │
│                                                                      │
│  ┌────────────────────┐                                              │
│  │ REPLAY PROTECTION  │  ✗ NONE                                      │
│  │                    │  No sequence numbers. No timestamps.          │
│  │                    │  No nonces. Captured frames replay            │
│  │                    │  successfully 100% of the time.               │
│  └────────────────────┘                                              │
│                                                                      │
│  ┌────────────────────┐                                              │
│  │ SESSION MGMT       │  ✗ NONE                                      │
│  │                    │  Every request is independent.                │
│  │                    │  No sessions, no state, no keepalive.        │
│  │                    │  One frame = one complete operation.          │
│  └────────────────────┘                                              │
│                                                                      │
│  ┌────────────────────┐                                              │
│  │ NON-REPUDIATION    │  ✗ NONE                                      │
│  │                    │  Requests have no source identity.            │
│  │                    │  Impossible to prove who sent what.           │
│  │                    │  Logs (if any) show only "a request arrived." │
│  └────────────────────┘                                              │
└──────────────────────────────────────────────────────────────────────┘
```

### Why It Stays This Way

```
  1. LEGACY: Billions of dollars of installed base can't be replaced
  2. RESOURCE CONSTRAINTS: Many devices have 8-bit MCUs, 2KB RAM
  3. REAL-TIME: Crypto adds latency; some processes need <10ms response
  4. COST: Adding crypto hardware to a $5 sensor makes it a $15 sensor
  5. INTEROPERABILITY: Modbus works because everything supports it
  6. AIR GAP ASSUMPTION: "It's behind a firewall" (it usually isn't)
```

### Vendor-Added Security (Non-Standard)

Some vendors bolt on security **outside the protocol**:

| Mechanism | Implementation | Strength |
|-----------|---------------|----------|
| Vendor password in registers | Writes to a "password register" required before writes accepted | **Weak** — plaintext, often default, stored in readable register |
| Service mode activation | Specific register sequence enables write access | **Weak** — sequence is static, replayable |
| Physical key/switch | Hardware switch enables service port | **Medium** — requires physical access but not on-wire security |
| Encrypted wrapper | TLS/DTLS tunnel over serial (rare) | **Strong** — but extremely rare in deployed equipment |
| Modbus/TCP Security | TLS on TCP port 802 (spec added 2018) | **Strong** — but adoption is <1% of installations |

---

## 16 · Attack Surface Map

### Threat Model by Layer

```
                        ┌──────────────────────────┐
                        │    APPLICATION LAYER      │
                        │                           │
                        │ • Register value tampering│
                        │ • Coil forcing             │
                        │ • Firmware upload          │
                        │ • Config extraction        │
                        │ • Vendor FC abuse          │
                        └────────────┬─────────────┘
                                     │
                        ┌────────────▼─────────────┐
                        │    PROTOCOL LAYER         │
                        │                           │
                        │ • Function code abuse     │
                        │ • Exception code recon     │
                        │ • Slave ID enumeration     │
                        │ • Broadcast exploitation   │
                        │ • Replay attacks           │
                        │ • Frame injection          │
                        │ • Fuzzing / malformed PDUs │
                        └────────────┬─────────────┘
                                     │
                        ┌────────────▼─────────────┐
                        │    DATA-LINK LAYER        │
                        │                           │
                        │ • CRC bypass (recalc)     │
                        │ • Timing attacks           │
                        │ • Frame splitting          │
                        │ • Bus collision            │
                        └────────────┬─────────────┘
                                     │
                        ┌────────────▼─────────────┐
                        │    PHYSICAL LAYER         │
                        │                           │
                        │ • Passive bus tap          │
                        │ • Active injection         │
                        │ • Man-in-the-middle        │
                        │ • Signal jamming           │
                        │ • Electromagnetic emanation│
                        │ • Connector access         │
                        └──────────────────────────┘
```

### Attack Catalog

| # | Attack | Layer | Prerequisites | Impact |
|---|--------|-------|---------------|--------|
| A1 | **Passive Eavesdropping** | Physical | Bus access | Full traffic visibility — register values, setpoints, firmware |
| A2 | **Slave Enumeration** | Protocol | Bus access | Map all devices on bus |
| A3 | **Register Dump** | Application | Bus access | Extract all readable data from every device |
| A4 | **Unauthenticated Write** | Application | Bus access | Modify any writable register — setpoints, config, alarms |
| A5 | **Coil Forcing** | Application | Bus access | Toggle physical outputs — compressors, valves, heaters |
| A6 | **Replay Attack** | Protocol | Captured traffic | Re-execute any previously observed command |
| A7 | **Man-in-the-Middle** | Physical | Inline position | Modify traffic in both directions invisibly |
| A8 | **Slave Impersonation** | Protocol | Bus access | Feed false data to master / capture master's writes |
| A9 | **Force Listen Only** | Protocol | Bus access | Take slave off bus (DoS) |
| A10 | **Bus Flooding** | Data-link | Bus access | Prevent legitimate communication |
| A11 | **Firmware Upload** | Application | Vendor FC knowledge | Arbitrary code execution on target device |
| A12 | **Broadcast Write** | Protocol | Bus access | Mass configuration change — all devices simultaneously |
| A13 | **Address Collision** | Physical | 2nd transmitter | Corrupt all responses, bus-wide DoS |
| A14 | **Timing Exploitation** | Data-link | Bus access | Frame corruption, state machine confusion |
| A15 | **Protocol Fuzzing** | Protocol | Bus access | Crashes, hangs, memory corruption, undefined behavior |

---

## 17 · Real-World Vulnerabilities

### Notable CVEs Involving Modbus

| CVE | Year | Affected | Description | CVSS |
|-----|------|----------|-------------|------|
| CVE-2017-6034 | 2017 | Schneider Electric Modicon | Unauthenticated Modbus commands → PLC stop | 9.8 |
| CVE-2017-6032 | 2017 | Schneider Electric Modicon | Cleartext transmission of sensitive data via Modbus | 7.5 |
| CVE-2019-6857 | 2019 | Schneider M221 | Modbus write to specific register → PLC denial of service | 7.5 |
| CVE-2022-45789 | 2022 | Schneider Modicon M340/M580 | Authentication bypass via Modbus FC 90 | 9.8 |
| CVE-2023-1548 | 2023 | Schneider OPC UA Module | Modbus TCP request causes module crash | 7.5 |
| CVE-2019-18256 | 2019 | HMI panels (various) | Modbus register read reveals stored passwords | 7.5 |
| CVE-2020-25159 | 2020 | Real Time Automation Modbus gateway | Stack buffer overflow via crafted Modbus TCP | 9.8 |

### Notable Incidents

| Year | Incident | Modbus Role |
|------|----------|-------------|
| 2015 | **Ukraine Power Grid Attack** | Modbus (and other ICS protocols) used to open breakers |
| 2017 | **TRITON/TRISIS** | Modbus-like protocol used to target Triconex safety controllers |
| 2021 | **Oldsmar Water Treatment** | HMI-level attack; underlying systems used Modbus RTU |
| Ongoing | **Shodan Modbus scans** | 50,000+ Modbus/TCP devices exposed on public internet |

---

## 18 · Wireshark Decoding

### Capturing Serial Modbus with Wireshark

Wireshark can't natively capture serial ports. Use **socat** to bridge:

```bash
# Method 1: socat → pcap file (via encapsulation)
# Record raw serial to file, decode later:
socat -x -v \
  /dev/ttyUSB0,raw,echo=0,b19200 \
  /dev/ttyUSB1,raw,echo=0,b19200 \
  2>&1 | tee serial_capture.log

# Method 2: ser2net or mbusd to bridge serial → TCP
# Then capture TCP with Wireshark (native Modbus TCP dissector)
mbusd -d -L /tmp/mbusd.log -p 5020 -s /dev/ttyUSB0 -S 19200 -P none
# In Wireshark: capture on lo, filter "tcp.port == 5020"
# Apply "Modbus/TCP" dissector
```

### Wireshark Display Filters

| Filter | Purpose |
|--------|---------|
| `modbus` | All Modbus traffic |
| `mbtcp` | Modbus/TCP only |
| `modbus.func_code == 3` | Read Holding Registers |
| `modbus.func_code == 6` | Write Single Register |
| `modbus.func_code == 16` | Write Multiple Registers |
| `modbus.func_code >= 65 && modbus.func_code <= 110` | Vendor-specific FCs |
| `modbus.exception_code` | Exception responses only |
| `mbtcp.unit_id == 1` | Traffic to/from Unit ID 1 |
| `modbus.reference_num == 100` | Register address 100 |

### What to Look For

```
  ┌────────────────────────────────────────────────────────────────┐
  │  IN A CAPTURE, PAY ATTENTION TO:                               │
  │                                                                │
  │  1. Write operations (FC 05, 06, 15, 16)                      │
  │     → What's being changed and to what values?                 │
  │                                                                │
  │  2. Vendor-specific FCs (65+, 100+)                            │
  │     → Undocumented commands — often the most powerful          │
  │                                                                │
  │  3. Register addresses accessed                                 │
  │     → Build the register map from observed traffic              │
  │                                                                │
  │  4. Exception responses                                        │
  │     → What failed? Why? What does the error reveal?            │
  │                                                                │
  │  5. Timing patterns                                            │
  │     → Polling interval, sequence of operations                 │
  │                                                                │
  │  6. Any authentication exchange                                 │
  │     → Vendor-specific auth is often just a register write      │
  │     → Look for writes before other operations begin            │
  │                                                                │
  │  7. Firmware transfer patterns                                 │
  │     → Large sequential file writes / vendor FC sequences       │
  └────────────────────────────────────────────────────────────────┘
```

---

## 19 · Quick Reference Card

### Common Serial Settings

| Setting | Try First | Then Try |
|---------|-----------|----------|
| Baud | 19200 | 9600, 38400, 115200 |
| Data bits | 8 | — |
| Parity | None | Even (Modbus spec default) |
| Stop bits | 1 | 2 (Modbus spec w/ no parity) |
| Flow control | None | — |

### Modbus RTU Frame Quick Decode

```
  [01] [03] [00 64] [00 0A] [C5 CD]
   │    │    │        │       └─► CRC-16 (low, high)
   │    │    │        └─► Quantity / Value
   │    │    └─► Start Address / Register Address
   │    └─► Function Code
   └─► Slave Address

  Response exception? FC byte has bit 7 set:
  [01] [83] [02] [C0 F1]
        │    └─► Exception code (02 = Illegal Data Address)
        └─► 0x83 = FC 0x03 + 0x80 (error flag)
```

### Critical Function Codes — At a Glance

| FC | What It Does | Danger Level |
|----|-------------|-------------|
| 01 | Read coils (bits) | ░░░ Read |
| 02 | Read discrete inputs (bits) | ░░░ Read |
| 03 | Read holding registers (16-bit) | ░░░ Read |
| 04 | Read input registers (16-bit) | ░░░ Read |
| **05** | **Write single coil** | **███ WRITE** |
| **06** | **Write single register** | **███ WRITE** |
| 08/04 | Force listen only mode | **███ DoS** |
| **15** | **Write multiple coils** | **███ WRITE** |
| **16** | **Write multiple registers** | **███ WRITE** |
| **21** | **Write file record** | **███ WRITE** |
| 43 | Device identification | ░░░ Recon |
| **65–72** | **Vendor-specific** | **███ UNKNOWN — TEST** |
| **100–110** | **Vendor-specific** | **███ UNKNOWN — TEST** |

### One-Liner Test Commands

```bash
# Read 10 holding registers from slave 1, starting at 0
modpoll -m rtu -a 1 -r 1 -c 10 -t 4 -b 19200 -p none /dev/ttyUSB0

# Write value 1234 to holding register 100 on slave 1
modpoll -m rtu -a 1 -r 100 -t 4 -b 19200 -p none /dev/ttyUSB0 1234

# Scan for slaves (IDs 1–247)
for i in $(seq 1 247); do
  timeout 1 modpoll -m rtu -a $i -r 1 -c 1 -t 4 -b 19200 -p none -1 /dev/ttyUSB0 2>&1 | \
    grep -v "Reply time" && echo "UID $i: RESPONDING"
done

# Passive hex dump of bus traffic
socat -x /dev/ttyUSB0,raw,echo=0,b19200 STDOUT 2>&1 | xxd

# TCP bridge (for tools that only speak Modbus TCP)
socat TCP-LISTEN:5020,reuseaddr,fork /dev/ttyUSB0,raw,echo=0,b19200
```

### Register Value Interpretation Cheat Sheet

| Raw Value | Possible Meanings |
|-----------|-------------------|
| 0x0000 | Zero, OFF, false, cleared |
| 0x0001 | One, ON, true |
| 0x00FF / 0xFF00 | Coil ON in different byte orders |
| 0x7FFF | +32767 (max signed 16-bit) |
| 0x8000 | -32768 (min signed 16-bit) or 32768 unsigned |
| 0xFFFF | -1 signed, 65535 unsigned, or "not configured" |
| Values near 0x00E6–0x0190 | Likely temperature (230–400 → 23.0–40.0°C with ×10 scaling) |
| Pairs of registers | 32-bit float (IEEE 754) — decode both together |
| Sequential ASCII values | String data (0x48=H, 0x65=e, 0x6C=l, 0x6F=o) |

---

## Appendix A — Glossary

| Term | Definition |
|------|-----------|
| **ADU** | Application Data Unit — full Modbus frame (address + PDU + error check) |
| **PDU** | Protocol Data Unit — FC + Data (without address and error check) |
| **MBAP** | Modbus Application Protocol header (TCP variant) |
| **MEI** | Modbus Encapsulated Interface (FC 43) |
| **FC** | Function Code |
| **UID** | Unit Identifier (slave address) |
| **Coil** | Single-bit read/write data point (digital output) |
| **Discrete Input** | Single-bit read-only data point (digital input) |
| **Holding Register** | 16-bit read/write data point |
| **Input Register** | 16-bit read-only data point |
| **CRC** | Cyclic Redundancy Check (error detection, NOT security) |
| **LRC** | Longitudinal Redundancy Check (ASCII mode) |
| **RTU** | Remote Terminal Unit (also the name of the binary serial mode) |
| **PLC** | Programmable Logic Controller |
| **SCADA** | Supervisory Control and Data Acquisition |
| **HMI** | Human-Machine Interface |
| **DCS** | Distributed Control System |
| **ICS** | Industrial Control System |
| **OT** | Operational Technology |
| **Half-duplex** | Communication in one direction at a time (shared wire) |
| **Full-duplex** | Simultaneous bidirectional communication (separate wires) |
| **Termination** | 120Ω resistor at bus ends to prevent signal reflections |
| **Bias resistors** | Pull-up/down resistors to define idle bus state |

## Appendix B — Protocol Specifications

| Document | Source |
|----------|--------|
| Modbus Application Protocol Specification V1.1b3 | modbus.org |
| Modbus over Serial Line Specification V1.02 | modbus.org |
| Modbus/TCP Specification | modbus.org |
| Modbus/TCP Security Protocol Specification | modbus.org |
| TIA/EIA-485-A (RS-485) | TIA |
| TIA/EIA-232-F (RS-232) | TIA |

---

> *"Modbus is the protocol that refuses to die. It was insecure by design in 1979,*  
> *and it's insecure by design in 2026. The only thing that changed is now it's on the internet."*

---
]]>