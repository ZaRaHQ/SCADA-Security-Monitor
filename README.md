# ICS/SCADA Protocol Security Monitor

## Overview
A native Windows desktop Intrusion Detection System (IDS) simulator designed to protect critical industrial infrastructure (OT) environments. This application simulates network traffic using the **Modbus/TCP** industrial protocol—commonly used in power grids, water plants, and manufacturing facilities—and implements real-time Deep Packet Inspection (DPI) to block malicious command injections.

## Key Features
* **Deep Packet Inspection (DPI) Engine:** Actively monitors simulated PLC registers (e.g., Water Pump Speed, Chemical Feed Valve) and automatically drops packets trying to write values outside safe operational limits (e.g., Pump RPM > 700).
* **Dynamic Modbus/TCP Hex Generator:** Programmatically translates high-level graphical UI changes (slider controls, dropdowns) into raw, network-accurate binary hexadecimal byte frames (e.g., `00 01 00 00 00 06 01 06 00 01 01 F4`) in real-time.
* **Security Event Logging:** Logs every transmission attempt with timestamps, showing raw payloads, decoded actions, and the defensive decisions (ALLOW/DROP) made by the security engine.
* **Sleek Desktop GUI:** Engineered with Python's CustomTkinter library to provide a modern, low-overhead dark-mode security console.

## Technical Stack
* **Language:** Python
* **GUI Framework:** CustomTkinter
* **OT Protocol:** Modbus/TCP (Simulated Payload Construction)

## How It Works
1. Select a target hardware register (like `Water_Pump_Speed`).
2. Adjust the slider to define the command value (RPM).
3. Click **Inject Modbus Packet**.
4. The monitor converts your inputs into the raw hex payload that would go over the wire.
5. The built-in rule engine inspects the payload. If it exceeds the critical safety threshold, the threat is flagged and blocked immediately.