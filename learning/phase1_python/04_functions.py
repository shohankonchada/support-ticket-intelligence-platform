
# 04_functions.py - turn classification and routing into functions

ROUTING = {
    "Network": "Network Team",
    "Database": "DBA Team",
    "Security": "Security Team",
    "Infrastructure": "Infrastructure Team",
    "Application": "Application Support Team",
}


def classify_ticket(title: str) -> str:
    """Return a category for a ticket title using keywords."""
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


def route_ticket(category: str, default_team: str = "Service Desk") -> str:
    """Return the team that should handle a category."""
    return ROUTING.get(category, default_team)


def process_ticket(ticket_id: int, title: str) -> dict:
    """Classify and route one ticket and return it as a dictionary."""
    category = classify_ticket(title)
    team = route_ticket(category)
    return {"id": ticket_id, "title": title, "category": category, "team": team}


# --- Calling the functions ---
print(classify_ticket("VPN keeps dropping"))
print(route_ticket("Database"))
print(route_ticket("Printer"))
print(route_ticket("Printer", default_team="Hardware Team"))

result = process_ticket(7, "Disk almost full on server")
print(result)

titles = ["Phishing email received", "Slow SQL report", "Excel crashes on open"]
for i, title in enumerate(titles, start=1):
    ticket = process_ticket(i, title)
    print(f"#{ticket['id']} {ticket['title']} -> {ticket['team']}")