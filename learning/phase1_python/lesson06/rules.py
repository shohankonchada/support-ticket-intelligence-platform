
# rules.py - keyword rules for classifying and routing tickets

ROUTING = {
    "Network": "Network Team",
    "Database": "DBA Team",
    "Security": "Security Team",
    "Infrastructure": "Infrastructure Team",
    "Application": "Application Support Team",
    "Unknown": "Service Desk",
}


def classify_ticket(title: str) -> str:
    """Return a category for a ticket title."""
    if not title.strip():
        return "Unknown"
    t = title.lower()
    if "vpn" in t or "wifi" in t or "dns" in t:
        return "Network"
    if "sql" in t or "database" in t:
        return "Database"
    if "password" in t or "phishing" in t:
        return "Security"
    if "server" in t or "disk" in t:
        return "Infrastructure"
    return "Application"


def route_ticket(category: str) -> str:
    """Return the team for a category."""
    return ROUTING.get(category, "Service Desk")


print("rules.py loaded, __name__ is:", __name__)

if __name__ == "__main__":
    # Quick self-test, runs only with: python rules.py
    print(classify_ticket("VPN down"))
    print(route_ticket("Database"))