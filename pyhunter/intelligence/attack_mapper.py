
ATTACK_MAPPINGS = {
    "PYH-001": {
        "framework": "MITRE ATT&CK",
        "technique_id": "T1110",
        "technique_name": "Brute Force",
        "tactic": "Credential Access",
        "url": "https://attack.mitre.org/techniques/T1110/",
    },
    "PYH-002": {
        "framework": "MITRE ATT&CK",
        "technique_id": "T1046",
        "technique_name": "Network Service Discovery",
        "tactic": "Discovery",
        "url": "https://attack.mitre.org/techniques/T1046/",
    },
    "PYH-003": {
        "framework": "MITRE ATT&CK",
        "technique_id": "T1110",
        "technique_name": "Brute Force",
        "tactic": "Credential Access",
        "url": "https://attack.mitre.org/techniques/T1110/",
    },
}


def map_alert_to_attack(alert):
    """Return ATT&CK context for a detection rule."""

    rule_id = alert.get("rule_id")

    mapping = ATTACK_MAPPINGS.get(rule_id)

    if not mapping:
        return {
            "mapped": False,
            "techniques": [],
        }

    return {
        "mapped": True,
        "techniques": [mapping],
    }

