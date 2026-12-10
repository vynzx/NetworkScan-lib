<div align="center">

```text
    _   __     __                      __                       
   / | / /__  / /__      ______  _____/ /________________ _____ 
  /  |/ / _ \/ __/ | /| / / __ \/ ___/ //_/ ___/ ___/ __ `/ __ \
 / /|  /  __/ /_ | |/ |/ / /_/ / /  / ,< (__  ) /__/ /_/ / / / /
/_/ |_/\___/\__/ |__/|__/\____/_/  /_/|_/____/\___/\__,_/_/ /_/ 
```

**NetworkScanLib** — A simple local network scanning library for Python.

</div>

---

## 📌 Features

- 🔍 **Network Scan** — Detect active devices on your local network using ICMP Ping.
- 📡 **ARP Scan** — Display the local ARP table to identify known IP and MAC addresses.
- 🖥️ **Windows Support** — Designed for Windows systems.
- 🐍 **Python** — Lightweight, with no external dependencies.

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/vynzx/NetworkScan-lib.gitYOUR_REPOSITORY_URL
cd NetworkScanLib
```

Install the library:

```bash
pip install .
```

## 🚀 Usage

Import the library:

```python
import networkscan
```

### Network Scan

Scan your local network for devices responding to Ping:

```python
networkscan.scan()
```

The scan tests addresses from `.1` to `.254` using ICMP Ping.

### ARP Scan

Display the local ARP table:

```python
networkscan.arpscan()
```

This uses the Windows `arp -a` command.

## ⏱️ Performance

> **Note:** A classic scan takes approximately 2 minutes.

The actual duration depends on your network, device response times and configuration.

## ⚙️ Requirements

- Windows
- Python 3.10+

## ⚠️ Limitations

- The scanner assumes a `/24` network (for example, `192.168.1.0/24`).
- Devices blocking ICMP requests may not appear in the scan.
- The ARP table only displays entries already known to your computer.
- The scanner is designed for IPv4 local networks.
# NetworkScan-lib
