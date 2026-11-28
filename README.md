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

## Web dashboard

Install the dependencies and start the local dashboard:

```bash
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000), create a local account, and sign in. The first page explains PyHunter's purpose and analysis scope; continue to the dashboard to upload one or more PCAP/PCAPNG, Linux auth log, or Windows EVTX files. An optional IOC JSON feed can be supplied; otherwise the project feed at `data/intelligence/iocs.json` is used. Each run is saved under `reports/` and can be downloaded as JSON, CSV, or a standalone HTML report. The **Report library** keeps links to previous reports. User accounts are stored in `data/pyhunter_users.sqlite3`; passwords are stored as hashes.

### Sample data and simulation

Open **Sample library** from the welcome page or use **Browse sample files** on the dashboard to browse and download the examples. All downloadable examples are stored in `data/samples/`. They include port scan PCAP, Windows EVTX, basic and brute-force SSH logs, mixed and distributed login attempts, an IOC-linked SSH log, and the matching synthetic IOC JSON feed. Pair `sample_auth_ioc_match.log` with `sample_iocs.json` to try custom-feed enrichment.

The dashboard's simulation panel can run any combination of the standard PCAP, synthetic SSH brute-force log, and Windows EVTX sample. The brute-force log produces a repeatable alert and matches the included test IOC feed. The samples are safe synthetic or project test data; analysis does not modify them.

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

## CyberOps academic report

The 26-page report is available at
[`reports/PyHunter_CyberOps_Academic_Report.pdf`](reports/PyHunter_CyberOps_Academic_Report.pdf).
Its source generator uses the existing project screenshots and includes
reserved areas for additional code screenshots. To regenerate it, install
the optional PDF dependency and run:

```bash
python -m pip install -r requirements-report.txt
python scripts/generate_cyberops_report.py
```
