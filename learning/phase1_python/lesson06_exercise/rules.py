
# rules.py
# Ticket classification and routing rules

ROUTING = {
    "Network": "Network Team",
    "Database": "DBA Team",
    "Security": "Security Team",
    "Infrastructure": "Infrastructure Team",
    "Application": "Application Support Team",
    "Unknown": "Service Desk"
}


def classify_ticket(title: str) -> str:
    """Classify a ticket title based on keywords."""

    if not title.strip():
        return "Unknown"

    t = title.lower()

    if "vpn" in t or "wifi" in t or "dns" in t:
        return "Network"

    if "sql" in t or "database" in t or "query" in t:
        return "Database"

    if "password" in t or "phishing" in t or "virus" in t:
        return "Security"

    if "server" in t or "disk" in t or "cpu" in t:
        return "Infrastructure"

    return "Application"


def get_priority(title: str) -> int:
    """Calculate ticket priority using keywords."""

    t = title.lower()

    if "urgent" in t or "down" in t or "outage" in t:
        return 1

    if "slow" in t or "error" in t:
        return 2

    return 3


# Self-test
if __name__ == "__main__":

    print("Testing ticket classification...")

    test_titles = [
        "VPN is down",
        "SQL database is slow",
        "Password error",
        "Server disk is not working",
        "Excel is not working",
        ""
    ]

    for title in test_titles:
        category = classify_ticket(title)
        priority = get_priority(title)

        print(
            f"{title!r} -> {category} "
            f"(Priority {priority})"
        )

    print("\nRouting test:")
    print(ROUTING["Network"])
    print(ROUTING["Database"])

    print("\nRules self-test completed!")
