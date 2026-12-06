# 03_lists_dicts.py - store tickets as dictionaries

# --- Lists ---
teams = ["Network Team", "DBA Team", "Security Team"]
print(teams[0])          # first item
print(teams[-1])         # last item
teams.append("Infra Team")
print(teams)
print("DBA Team" in teams)

# --- A dictionary = one ticket ---
ticket = {
    "id": 101,
    "title": "VPN not connecting",
    "category": "Network",
    "priority": 2,
    "resolved": False,
}

print(ticket["title"])
ticket["resolved"] = True          # change a value
ticket["team"] = "Network Team"    # add a new key
print(ticket)

print(ticket.get("assignee", "Unassigned"))   # key missing -> default

for key, value in ticket.items():
    print(f"{key}: {value}")

# --- A list of dictionaries = many tickets ---
tickets = [
    {"id": 1, "title": "VPN down", "category": "Network", "priority": 1},
    {"id": 2, "title": "Slow SQL query", "category": "Database", "priority": 3},
    {"id": 3, "title": "Phishing email", "category": "Security", "priority": 1},
]

for t in tickets:
    print(f"#{t['id']} {t['title']} [{t['category']}]")

# Only the priority-1 tickets
urgent = [t["title"] for t in tickets if t["priority"] == 1]
print("Urgent:", urgent)

# Count tickets per category with a dict
counts = {}
for t in tickets:
    cat = t["category"]
    counts[cat] = counts.get(cat, 0) + 1
print(counts)