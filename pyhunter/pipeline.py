
from pyhunter.ingestion.pcap_reader import read_pcap
from pyhunter.ingestion.authlog_reader import read_authlog
from pyhunter.ingestion.evtx_reader import read_evtx

from pyhunter.normalization.event_normalizer import normalize_events
from pyhunter.detection.engine import run_detection_engine

from pyhunter.intelligence.feed_loader import load_ioc_feed
from pyhunter.intelligence.enricher import enrich_alerts
from pyhunter.intelligence.context_engine import enrich_threat_context


def run_ingestion_pipeline(
    pcap_path=None,
    authlog_path=None,
    evtx_path=None,
):
    """Ingest and normalize available security events."""

    normalized_events = []

    if pcap_path:
        print("[*] Reading PCAP...")
        events = read_pcap(pcap_path)
        normalized_events.extend(normalize_events(events, "pcap"))

    if authlog_path:
        print("[*] Reading Linux authentication logs...")
        events = read_authlog(authlog_path)
        normalized_events.extend(normalize_events(events, "authlog"))

    if evtx_path:
        print("[*] Reading Windows EVTX...")
        events = read_evtx(evtx_path)
        normalized_events.extend(normalize_events(events, "evtx"))

    print(f"[+] Normalized events: {len(normalized_events)}")

    return normalized_events


def run_full_pipeline(
    pcap_path=None,
    authlog_path=None,
    evtx_path=None,
    ioc_feed_path="data/intelligence/iocs.json",
):
    """Run ingestion, normalization, detection, and advanced threat enrichment."""

    # Phase 1: Ingestion and normalization
    events = run_ingestion_pipeline(
        pcap_path=pcap_path,
        authlog_path=authlog_path,
        evtx_path=evtx_path,
    )

    # Phase 2: Detection
    print("\n[*] Starting detection engine...")
    alerts = run_detection_engine(events)

    # Phase 3: Threat intelligence loading
    print("\n[*] Loading threat intelligence...")
    feed = load_ioc_feed(ioc_feed_path)

    # Phase 4: IOC enrichment
    print("[*] Enriching alerts with IOC information...")
    enriched_alerts = enrich_alerts(
        alerts,
        events,
        feed["indicators"],
    )

    # Phase 5: Advanced threat context enrichment
    print("[*] Building advanced threat context...")
    final_alerts = enrich_threat_context(
        enriched_alerts,
        events,
    )

    # Phase 6: Pipeline statistics
    enriched_count = sum(
        1 for alert in final_alerts
        if alert["threat_intelligence"]["enriched"]
    )

    critical_count = sum(
        1 for alert in final_alerts
        if alert["risk_assessment"]["level"] == "critical"
    )

    correlated_count = sum(
        1 for alert in final_alerts
        if alert["correlation"]["correlated"]
    )

    # Phase 7: Return final results
    return {
        "events": events,
        "alerts": final_alerts,
        "summary": {
            "total_events": len(events),
            "total_alerts": len(final_alerts),
            "enriched_alerts": enriched_count,
            "ioc_count": len(feed["indicators"]),
            "critical_risk_alerts": critical_count,
            "correlated_alerts": correlated_count,
        },
    }
