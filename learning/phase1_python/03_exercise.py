# Your exercise. Create 03_exercise.py:

# Make a list of at least 6 ticket dicts, each with id, title, category, priority (1 to 3) and resolved (True/False). Leave the priority key out of one ticket on purpose.
# Make a routing dict that maps category to team: {"Network": "Network Team", "Database": "DBA Team", ...} for all 5 categories.
# Loop over the tickets and add a "team" key to each one using the routing dict (no if/elif chain this time).
# Print each ticket as #3 Phishing email -> Security Team (priority 1). Use .get() so the ticket without a priority prints priority unknown instead of crashing.
# Build a dict counting tickets per team and print it.
# With a list comprehension, print the titles of tickets that are not resolved.



# 03_exercise.py
# Support Ticket Management System

# Step 1: Create a list of ticket dictionaries
tickets = [
    {
        "id": 1,
        "title": "VPN not connecting",
        "category": "Network",
        "priority": 2,
        "resolved": False
    },
    {
        "id": 2,
        "title": "SQL query running slowly",
        "category": "Database",
        "priority": 1,
        "resolved": True
    },
    {
        "id": 3,
        "title": "Phishing email",
        "category": "Security",
        "priority": 1,
        "resolved": False
    },
    {
        "id": 4,
        "title": "Server CPU utilization high",
        "category": "Infrastructure",
        "priority": 3,
        "resolved": True
    },
    {
        "id": 5,
        "title": "Application login failure",
        "category": "Application",
        "resolved": False
    },
    {
        "id": 6,
        "title": "WiFi connection issue",
        "category": "Network",
        "priority": 2,
        "resolved": True
    }
]


# Step 2: Create a routing dictionary
routing = {
    "Network": "Network Team",
    "Database": "DBA Team",
    "Security": "Security Team",
    "Infrastructure": "Infrastructure Team",
    "Application": "Application Support Team"
}


# Step 3: Initialize team counters
team_counts = {}


# Step 4: Loop through tickets and assign teams
for ticket in tickets:

    # Get the team based on ticket category
    team = routing[ticket["category"]]

    # Add team to the ticket dictionary
    ticket["team"] = team

    # Get priority safely
    priority = ticket.get("priority", "unknown")

    # Print ticket details
    print(
        f"#{ticket['id']} {ticket['title']} "
        f"-> {team} (priority {priority})"
    )

    # Count tickets assigned to each team
    team_counts[team] = team_counts.get(team, 0) + 1


# Step 5: Print tickets per team
print("\nTickets per Team")
print("----------------")

for team, count in team_counts.items():
    print(f"{team}: {count}")


# Step 6: Find unresolved tickets using list comprehension
unresolved_tickets = [
    ticket["title"]
    for ticket in tickets
    if not ticket["resolved"]
]

print("\nUnresolved Tickets")
print("------------------")

for title in unresolved_tickets:
    print(title)
