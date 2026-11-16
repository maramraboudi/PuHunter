
from pyhunter.detection.rules import (
    detect_ssh_brute_force,
    detect_port_scanning,
    detect_windows_auth_failures,
)


def run_detection_engine(events):
    """Run all enabled detection rules against normalized events."""

    alerts = []

    print("[*] Running SSH brute-force detection...")
    alerts.extend(detect_ssh_brute_force(events))

    print("[*] Running port scan detection...")
    alerts.extend(detect_port_scanning(events))

    print("[*] Running Windows authentication detection...")
    alerts.extend(detect_windows_auth_failures(events))

    # Remove duplicate alerts generated from overlapping windows.
    unique_alerts = {}
    for alert in alerts:
        key = (alert["rule_id"], alert["source_ip"])
        existing = unique_alerts.get(key)

        if existing is None or (
            alert["event_count"] > existing["event_count"]
        ):
            unique_alerts[key] = alert

    results = list(unique_alerts.values())

    print(f"[+] Detection completed: {len(results)} alert(s)")

    return results

