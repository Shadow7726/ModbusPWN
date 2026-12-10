# ModbusPWN Monitor Pro — Installation Guide

## Step 1: Install Python (if running from source)

> **Skip this step if you're using the pre-built .exe**

Download Python 3.10–3.12 from [python.org](https://www.python.org/downloads/)

During install, check **"Add Python to PATH"**.

Then install pyserial:
```cmd
pip install pyserial
```

---

## Step 2: Install com0com (Virtual COM Port Driver)

com0com creates a **virtual COM port pair** — two ports connected to each other inside Windows. 
Our monitor sits on one end, your technician .exe sits on the other.

### Download

Download com0com from: https://sourceforge.net/projects/com0com/files/com0com/3.0.0.0/

Pick: `com0com-3.0.0.0-i386-and-x64-signed.zip`

### Install

1. Extract the zip
2. Run **`Setup_com0com_v3.0.0_W7_x64_signed.exe`** (use the x86 version if on 32-bit Windows)
3. Follow the installer — accept defaults
4. After install, the **com0com Setup GUI** opens automatically

---

## Step 3: Configure com0com Port Pair

This is the critical step. You need to create a port pair with **real COM port names** (COM10 ↔ COM11).

### Using the com0com GUI (Setup for com0com window):

```
┌─────────────────────────────────────────────────────────────┐
│  You should see pairs like:                                  │
│    Virtual Port Pair 0: CNCA0 ── CNCB0                       │
│    Virtual Port Pair 1: COM#  ── COM#                        │
│                                                              │
│  The COM# and CNCA/CNCB names are NOT usable by .exe tools. │
│  You must rename them to real COM port numbers.              │
└─────────────────────────────────────────────────────────────┘
```

**Do this:**

1. In the GUI, click on **Virtual Port Pair 1** (or any pair showing `COM#`)
2. In the left text box (CNCA side), clear it and type: **`COM10`**
3. In the right text box (CNCB side), clear it and type: **`COM11`**
4. Click **`Apply`**
5. You should see:
   ```
   Virtual Port Pair 1
     ├── COM10
     └── COM11
   ```

> **Important:** Use COM numbers that don't conflict with existing ports. 
> If you already have COM1-COM9 in use, COM10 and COM11 are safe.

### Using the command line (alternative):

Open **Administrator Command Prompt** and run:

```cmd
cd "C:\Program Files (x86)\com0com"
setupc.exe install PortName=COM10 PortName=COM11
```

### Verify in Device Manager

1. Open **Device Manager** (Win+X → Device Manager)
2. Expand **Ports (COM & LPT)**
3. You should see:
   ```
   ├── COM10 (com0com serial port)
   ├── COM11 (com0com serial port)
   ├── Communications Port (COM3)
   └── Silicon Labs CP210x USB to UART Bridge (COM7)
   ```

If COM10 and COM11 appear, you're ready.

---

## Step 4: Understand the Setup

```
┌──────────────┐                ┌────────────────────────────┐                 ┌───────────────┐
│              │    RS-485      │                            │    com0com      │               │
│     PLC      │◄──────────────►│   ModbusPWN Monitor Pro    │◄───────────────►│  Tech .exe    │
│              │    COM7        │                            │  COM10 ↔ COM11  │               │
│              │  (physical     │   Opens: COM7 + COM10      │  (virtual pair) │  Opens: COM11 │
│              │   cable)       │   Sees ALL traffic          │                 │  (thinks it's │
│              │                │   Logs everything           │                 │   the real    │
└──────────────┘                └────────────────────────────┘                 │   COM port)   │
                                                                               └───────────────┘
```

| Port   | Who uses it         | What it is                           |
|--------|---------------------|--------------------------------------|
| COM7   | Monitor (physical)  | Your USB-to-RS485 adapter to the PLC |
| COM10  | Monitor (virtual)   | Our end of the com0com pair          |
| COM11  | Technician .exe     | The other end — the .exe opens this  |

---

## Step 5: Run ModbusPWN Monitor

### Option A: Run the .exe

```cmd
ModbusPWN-Monitor.exe
```

### Option B: Run from Python source

```cmd
python modbus_monitor_pro.py
```

### When the tool starts:

```
Select mode:
  [1] COM Pair Proxy     ← SELECT THIS

Serial ports:
  [1] COM7     Silicon Labs CP210x USB to UART Bridge
  [2] COM3     Communications Port
  [3] COM10    com0com serial port
  [4] COM11    com0com serial port

Select [1-4] or type path: 1          ← Pick COM7 (your physical adapter)

Baud [1-5] or value (default 9600): 1 ← 9600 baud (match your PLC)
Parity [N/E/O] (N):                   ← Press Enter (default N)
Verbose decode? [y/N]: y              ← y for full decode
Show hex dump? [y/N]: y               ← y to see raw bytes
WRITE ops only? [y/N]:                ← Enter for all traffic (or y for writes only)
Filter UID (blank=all):               ← Enter for all devices
Capture file (blank=auto):            ← Enter for auto-named file

Monitor port (this tool opens it, e.g. COM10): COM10
Technician .exe port (the other end, e.g. COM11): COM11
```

You should see:
```
══════════════════════════════════════════════════════════
  COM PAIR BRIDGE ACTIVE
  Physical (PLC) : COM7
  Monitor (ours) : COM10
  Tech .exe uses : COM11
══════════════════════════════════════════════════════════
  Now point your technician .exe to COM11
  All traffic will be captured transparently.
══════════════════════════════════════════════════════════
```

### Now open your technician tool and set it to use COM11.

Every Modbus frame will be captured, decoded, and displayed in real-time.

---

## Step 6: When Done (Ctrl+C)

Press **Ctrl+C** to stop monitoring. The tool will:

1. Display session statistics (requests, responses, exceptions, latency)
2. Save capture files:
   - `capture_YYYYMMDD_HHMMSS.json` — full capture data (for replay)
   - `capture_YYYYMMDD_HHMMSS.csv` — spreadsheet-friendly
   - `capture_YYYYMMDD_HHMMSS.hex` — raw hex dump
   - `capture_YYYYMMDD_HHMMSS_audit.txt` — security audit report

---

## Troubleshooting

### "COM10 NOT FOUND in system!"

com0com ports aren't created yet. See Step 3 above.

### "Access denied" or "Port in use"

Another program is using that port. Close any other serial tools, then retry.

### Tool closes immediately

v1.1.0+ never closes silently. If it does crash, check `modbus_monitor_debug.log` 
in the same folder as the .exe — it has the full error details.

### Tech .exe can't connect to COM11

1. Make sure ModbusPWN Monitor is running first (it must be on COM10 before the .exe opens COM11)
2. Check Device Manager shows COM11 as a com0com port
3. Try swapping: Monitor on COM11, Tech .exe on COM10

### No data showing up

1. Check baud rate matches your PLC (try 19200 if 9600 doesn't work)
2. Check parity setting matches
3. Try Passive Tap mode (option 4) on COM7 directly to verify the physical connection works

---

## Build the .exe Yourself

```cmd
pip install pyserial pyinstaller
pyinstaller --onefile --name ModbusPWN-Monitor modbus_monitor_pro.py
```

Output: `dist\ModbusPWN-Monitor.exe`
