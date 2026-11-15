# PyHunter

PyHunter is a Python-based threat-hunting toolkit for extracting structured events from Linux authentication logs, Windows Security EVTX logs, and PCAP/PCAPNG network captures.

## Features

- Parse SSH authentication failures, invalid-user attempts, and successful logins from Linux `auth.log` files.
- Extract failed logon events (Windows Event ID 4625) from EVTX files.
- Extract IP network traffic, TCP/UDP ports, TCP flags, and DNS queries from PCAP/PCAPNG captures.
- Return events as Python dictionaries for further analysis.

## Requirements

- Python 3.10 or later

## Installation

Clone the repository and install its dependencies:

```bash
git clone https://github.com/maramraboudi/PuHunter.git
cd PuHunter
python -m pip install -r requirements.txt
```

## Usage

The readers are available as Python functions:

```python
from pyhunter.ingestion.authlog_reader import read_authlog
from pyhunter.ingestion.evtx_reader import read_evtx
from pyhunter.ingestion.pcap_reader import read_pcap

auth_events = read_authlog("data/samples/auth.log", year=2026)
windows_events = read_evtx("data/samples/Security.evtx")
network_events = read_pcap("data/samples/sample.pcap")

for event in auth_events:
    print(event)
```

`read_authlog` uses the current year when `year` is omitted. Each reader returns a list of dictionaries. Missing input files raise `FileNotFoundError`; parsing errors in EVTX or PCAP input are reported as `RuntimeError`.

The sample data is in [`data/samples/`](data/samples/). To regenerate the sample capture, run:

```bash
python scripts/generate_sample_pcap.py
```

## Tests

Run the test suite from the repository root:

```bash
python -m pytest
```
