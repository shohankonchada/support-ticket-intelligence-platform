# Your exercise. Create 04_exercise.py:

# Copy ROUTING, classify_ticket and route_ticket from the lesson. Fix the " " blank-title issue from your 1.2 review: if the title is empty or only spaces, classify_ticket should return "Unknown".
# Write get_priority(title: str) -> int: returns 1 if the title contains "urgent", "down" or "outage", 2 if it contains "slow" or "error", otherwise 3.
# Write process_ticket(ticket_id, title) that returns a dict with id, title, category, team and priority.
# Write summarize(tickets: list) -> dict that takes a list of processed ticket dicts and returns (not prints) a dict counting tickets per team.
# In the main part, process at least 6 titles (include one blank one), print each, then print the summary.
# Give every function a docstring and type hints.




# 04_exercise.py
# Support Ticket Processing System

# Step 1: Routing dictionary
ROUTING = {
    "Network": "Network Team",
    "Database": "DBA Team",
    "Security": "Security Team",
    "Infrastructure": "Infrastructure Team",
    "Application": "Application Support Team",
    "Unknown": "Service Desk"
}


# Step 2: Classify ticket based on keywords
def classify_ticket(title: str) -> str:
    """Classify a ticket title into a category."""

    # Handle empty or whitespace-only titles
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


# Step 3: Route ticket to the responsible team
def route_ticket(category: str, default_team: str = "Service Desk") -> str:
    """Return the responsible team for a ticket category."""

    return ROUTING.get(category, default_team)


# Step 4: Calculate ticket priority
def get_priority(title: str) -> int:
    """Return priority 1, 2, or 3 based on ticket keywords."""

    t = title.lower()

    if "urgent" in t or "down" in t or "outage" in t:
        return 1

    if "slow" in t or "error" in t:
        return 2

    return 3


# Step 5: Process one complete ticket
def process_ticket(ticket_id: int, title: str) -> dict:
    """Classify, route, and assign priority to one ticket."""

    category = classify_ticket(title)
    team = route_ticket(category)
    priority = get_priority(title)

    return {
        "id": ticket_id,
        "title": title,
        "category": category,
        "team": team,
        "priority": priority
    }


# Step 6: Generate team-wise ticket summary
def summarize(tickets: list) -> dict:
    """Return the number of tickets assigned to each team."""

    summary = {}

    for ticket in tickets:
        team = ticket["team"]

        summary[team] = summary.get(team, 0) + 1

    return summary


# ==========================================
# MAIN PROGRAM
# ==========================================

# Step 7: List of ticket titles
titles = [
    "VPN connection outage - urgent",
    "SQL query running slow",
    "Phishing email received",
    "Server is down",
    "Application login error",
    "",
    "Database outage",
    "   "
]

# Step 8: Process all tickets
processed_tickets = []

for i, title in enumerate(titles, start=1):

    ticket = process_ticket(i, title)

    processed_tickets.append(ticket)

    print(
        f"#{ticket['id']} {ticket['title']!r} "
        f"-> {ticket['category']} "
        f"-> {ticket['team']} "
        f"(priority {ticket['priority']})"
    )


# Step 9: Generate and print summary
summary = summarize(processed_tickets)

print("\nTicket Summary")
print("--------------------")

for team, count in summary.items():
    print(f"{team}: {count}")
