<div align="center">

```
 ██████╗ ██████╗  █████╗ ██╗   ██╗███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗     
██╔════╝ ██╔══██╗██╔══██╗╚██╗ ██╔╝██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║     
██║  ███╗██████╔╝███████║ ╚████╔╝ ███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║     
██║   ██║██╔══██╗██╔══██║  ╚██╔╝  ╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║     
╚██████╔╝██║  ██║██║  ██║   ██║   ███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗
 ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝
```

# 🛡️ GraySentinel Security Suite

**A Python-based SOC simulation toolkit for real-time threat detection and network vulnerability assessment.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Kali Linux](https://img.shields.io/badge/Kali_Linux-557C94?style=for-the-badge&logo=kali-linux&logoColor=white)](https://kali.org)
[![Scapy](https://img.shields.io/badge/Scapy-2.7.0-009688?style=for-the-badge)](https://scapy.net)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()

> *"Security is not a product, but a process."* — Bruce Schneier

**Developed by:** Satyam Kumar Prince &nbsp;|&nbsp; Cybersecurity Enthusiast &nbsp;|&nbsp; SOC Operations

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Architecture](#-architecture)
- [Key Features](#-key-features)
- [Technical Stack](#️-technical-stack)
- [Installation](#-installation--setup)
- [Usage](#-usage)
- [Proof of Concept](#-proof-of-concept)
- [How It Works](#-how-it-works)
- [Project Structure](#-project-structure)
- [License](#-license)

---

## 🔍 Overview

**GraySentinel** is a multi-layered security suite built from scratch on Kali Linux, designed to simulate the core detection capabilities of a real-world Security Operations Center (SOC). It provides **Host-Based Intrusion Detection** combined with **Network Vulnerability Assessment** — two of the most critical pillars in defensive cybersecurity.

This project demonstrates hands-on knowledge of:
- TCP/IP packet crafting and network protocol analysis
- Cryptographic hashing (SHA-256) for file integrity verification
- Real-time threat detection and incident logging
- Vulnerability fingerprinting and service identification

---

## 🏗️ Architecture

```
                    ┌─────────────────────────────────┐
                    │     GRAYSENTINEL DASHBOARD       │
                    │          sentinel.py             │
                    └──────────────┬──────────────────┘
                                   │
               ┌───────────────────┼───────────────────┐
               │                   │                   │
    ┌──────────▼──────────┐ ┌──────▼──────────┐ ┌─────▼──────────┐
    │  File Integrity     │ │  Network        │ │  Incident      │
    │  Monitor (FIM)      │ │  Port Sweeper   │ │  Log Viewer    │
    │  fim.py             │ │  portsweep.py   │ │  alerts.log    │
    └──────────┬──────────┘ └──────┬──────────┘ └────────────────┘
               │                   │
    ┌──────────▼──────────┐ ┌──────▼──────────┐
    │  SHA-256 Hashing    │ │  TCP SYN Scan   │
    │  Baseline JSON      │ │  Banner Grab    │
    │  Real-time Diff     │ │  Vuln Check     │
    └─────────────────────┘ └─────────────────┘
```

---

## 🚀 Key Features

### 🔒 File Integrity Monitor (FIM) — `fim.py`
| Feature | Description |
|---------|-------------|
| **SHA-256 Baselining** | Cryptographically fingerprints every monitored file |
| **Real-time Detection** | Polls every 5 seconds for MODIFIED, DELETED, or NEW files |
| **Persistent Baseline** | Saves state to `baseline.json` — survives script restarts |
| **Forensic Logging** | Timestamps all incidents to `alerts.log` |
| **Smart Exclusions** | Skips `venv/` and `.git/` automatically to reduce noise |

### 🌐 Stealth Network Auditor — `portsweep.py`
| Feature | Description |
|---------|-------------|
| **TCP SYN Scan** | Half-open "stealth" scan using Scapy — avoids completing the handshake |
| **Banner Grabbing** | Reads service identification strings from open ports |
| **Vulnerability Heuristics** | Automatically flags outdated software versions |
| **Port Intelligence** | Targets the 10 most critical SOC ports |

### 🖥️ Centralized Dashboard — `sentinel.py`
- Unified command interface for all tools
- Live timestamp display
- One-command access to logs, scans, and monitoring

---

## 🛠️ Technical Stack

| Category | Technology |
|----------|-----------|
| **Language** | Python 3.10+ |
| **Packet Crafting** | Scapy 2.7.0 |
| **Cryptography** | `hashlib` — SHA-256 |
| **Networking** | `socket` — Banner Grabbing / TCP |
| **Platform** | Kali Linux (VirtualBox) |

**Protocols Implemented:**
- **TCP Flags** — SYN (`0x02`) and SYN-ACK (`0x12`) detection for stealth scanning
- **SHA-256** — File integrity fingerprinting
- **ARP** — MAC address resolution during network scanning

---

## 📦 Installation & Setup

### Prerequisites
- Kali Linux (or any Debian-based Linux)
- Python 3.10+
- Root/sudo access (required for raw packet crafting)

### Step-by-step

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/GraySentinel.git
cd GraySentinel

# 2. Create and activate the virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## 🎮 Usage

### Launch the Main Dashboard
```bash
python3 sentinel.py
```

You'll see the GraySentinel Command Center:
```
================================================
        GRAYSENTINEL SECURITY DASHBOARD
        Operator: SATYAM KUMAR PRINCE
        Time: 2026-03-26 20:24:51
================================================
[1] Launch File Integrity Monitor (FIM)
[2] Run Network Port Sweep (Stealth)
[3] View Incident Logs (alerts.log)
[4] Exit GraySentinel
================================================
```

### Run individual tools

```bash
# File Integrity Monitor
python3 fim.py

# Stealth Port Scanner (requires root for raw packets)
sudo ./venv/bin/python3 portsweep.py

# View security logs
cat alerts.log
```

---

## 📸 Proof of Concept

### 1. Vulnerability Detection — Outdated Apache Server Flagged
![Vulnerability Alert](screenshots/audit_vulnerability.png)
> GraySentinel identifies Port 80 as OPEN, grabs the `Apache/2.4.18` banner, and immediately fires a **⚠️ VULNERABILITY ALERT** for the outdated version.

---

### 2. Security Dashboard — Live Command Center
![Dashboard](screenshots/dashboard.png)
> The centralized `sentinel.py` dashboard showing the operator name, live timestamp, and FIM actively catching unauthorized modifications.

---

### 3. Real-time FIM Alerts — File Tampering Caught
![FIM Alerts](screenshots/fim_log.png)
> The File Integrity Monitor logging multiple `🚨 MODIFIED` events with precise timestamps — exactly how a HIDS works in a production SOC environment.

---

### 4. Stealth Port Scan — Open Port Discovered
![Stealth Scan](screenshots/stealth_scan.png)
> A TCP SYN scan discovering an open port on `127.0.0.1` without completing the full three-way handshake.

---

### 5. Environment & Dependency Setup
![Setup](screenshots/setup_install.png)
> Proper Python virtual environment setup with `scapy` and `cryptography` installed — demonstrating professional development workflow.

---

## 🔬 How It Works

### File Integrity Monitor (SHA-256 Hashing)

1. **Baseline Phase** — On first run, walks the target directory and calculates a SHA-256 hash for every file, stored in `baseline.json`
2. **Monitor Phase** — Every 5 seconds, recalculates hashes and compares against the saved baseline
3. **Alert Phase** — Any mismatch triggers a timestamped `🚨` alert, logged to `alerts.log`

```
File → Read 4096-byte chunks → SHA-256 Hash → Compare to Baseline → Alert if mismatch
```

### Stealth TCP SYN Scan

The classic "half-open" scan exploits the TCP three-way handshake:

```
GraySentinel  ──── SYN ────►  Target
GraySentinel  ◄── SYN-ACK ──  Target   (Port is OPEN!)
GraySentinel  ──── RST ────►  Target   (Reset — never logged as a full connection)
```

If the target responds with `RST-ACK`, the port is closed. No response = filtered/firewalled.

### Banner Grabbing + Vulnerability Check

After detecting an open port, GraySentinel connects via socket and reads the first 1024 bytes (the service "banner"). It then cross-references this against a dictionary of known-vulnerable version strings and fires an alert if a match is found.

---

## 📁 Project Structure

```
GraySentinel/
├── 📄 sentinel.py          # Main dashboard / command center
├── 📄 fim.py               # File Integrity Monitor (HIDS)
├── 📄 portsweep.py         # Stealth Network Auditor
├── 📄 requirements.txt     # Python dependencies
├── 📄 README.md            # This file
├── 📄 LICENSE              # MIT License
├── 📄 .gitignore           # Git exclusions
└── 📁 screenshots/         # Proof of concept images
    ├── audit_vulnerability.png
    ├── dashboard.png
    ├── fim_alerts.png
    ├── fim_log.png
    ├── stealth_scan.png
    ├── portsweep_demo.png
    └── setup_install.png
```

---

## 🗺️ Roadmap

- [ ] JSON log output for SIEM ingestion (Splunk / Wazuh compatible)
- [ ] Email / webhook alerting for critical events
- [ ] IP range scanning with CIDR notation support
- [ ] CVE database integration for real-time vulnerability lookup
- [ ] Web dashboard using Flask

---

## ⚠️ Disclaimer

GraySentinel is intended **strictly for educational purposes** and use on systems you own or have explicit written permission to test. Unauthorized scanning of networks is illegal. Always practice ethical hacking.

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ on Kali Linux**

*If this project helped you, consider giving it a ⭐ on GitHub!*

</div>
