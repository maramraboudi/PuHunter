# PyHunter project report assets

This folder collects screenshots and concise explanations for a project walkthrough or written report. The application screenshots were captured from the local PyHunter app using bundled test data. The code screenshots show syntax-highlighted views of the main Flask application and pipeline.

## Application screenshots

### 1. Mission and scope

![PyHunter mission and scope page](screenshots/01-project-overview.jpg)

The welcome page introduces the purpose of PyHunter, the supported evidence formats, its detection focus, and the limits of the results. It frames the tool as offline evidence analysis rather than live monitoring.

### 2. Dashboard

![PyHunter dashboard](screenshots/02-dashboard.jpg)

The dashboard is the main working view. It summarizes events, alerts, higher-priority findings, and IOC enrichment, then provides evidence upload and sample simulation controls.

### 3. Sample evidence library

![Sample evidence library](screenshots/03-sample-library.jpg)

The sample library lists the included PCAP, auth-log, EVTX, and IOC examples with descriptions and download actions. Sample files are stored in `data/samples/`.

### 4. Simulation summary

![Simulation summary](screenshots/04-simulation-summary.jpg)

The bundled PCAP, synthetic SSH log, and Windows EVTX files were analyzed together. This run normalized 19 events and produced two detections, including one high-priority alert and one IOC-enriched alert.

### 5. Detection findings

![Detection findings](screenshots/05-detection-findings.jpg)

The results view shows the SSH brute-force and port-scan detections, source IPs, event counts, time context, and report download options.

### 6. Report library

![PyHunter report library](screenshots/06-report-library.jpg)

The report library lists saved investigations and gives access to each report in JSON, CSV, and HTML formats.

## Code screenshots

### 1. Application setup

![app.py imports and configuration](code-screenshots/01-app-bootstrap.jpg)

This view shows the Flask application imports, project paths, upload types, sample catalog, and local app configuration in `app.py`.

### 2. Authentication and request handling

![app.py authentication helper and upload handling](code-screenshots/02-app-auth.jpg)

This view highlights the SQLite user store, password hash verification, login guard, and secure upload filename handling in `app.py`.

### 3. Pipeline orchestration

![PyHunter pipeline](code-screenshots/03-pipeline.jpg)

`pyhunter/pipeline.py` connects source readers to event normalization, the detection engine, IOC loading, alert enrichment, and contextual risk assessment.

## Project structure to reference in a report

| Area | Files | Role |
|---|---|---|
| Web application | `app.py`, `templates/`, `static/` | Authentication, dashboard pages, uploads, sample browsing, and report downloads |
| Ingestion | `pyhunter/ingestion/` | PCAP, Linux auth-log, and Windows EVTX readers |
| Normalization | `pyhunter/normalization/event_normalizer.py` | Common event schema across evidence sources |
| Detection | `pyhunter/detection/` | SSH/Windows authentication failure and port-scan rules |
| Intelligence | `pyhunter/intelligence/` | IOC feed validation, matching, correlation, ATT&CK context, and risk scoring |
| Reporting | `pyhunter/reporting/` and `/report/<id>/<format>` | Structured and downloadable investigation results |
| Test data | `data/samples/`, `data/intelligence/iocs.json` | Reproducible local examples and simulation inputs |
| Automated checks | `tests/` | Reader, normalization, detection, and intelligence unit coverage |

## Suggested report outline

1. **Problem and objective**: explain why combining endpoint authentication and network evidence helps a hunter investigate suspicious activity.
2. **Scope**: list supported input formats and state that the current app analyzes saved files rather than monitoring live systems.
3. **Architecture**: describe ingestion, normalization, detection, enrichment, and report generation using the project structure above.
4. **Detection examples**: use the simulation findings screenshot to discuss the brute-force and port-scan results.
5. **User workflow**: show the mission page, dashboard, sample library, and report library.
6. **Limitations and next steps**: explain that rules cover focused behaviors and risk scores are prioritization aids, not probabilities or proof of compromise.

All application screenshots use the `Report Preview` local preview identity and synthetic/project sample evidence. No external account data is included in the report images.
