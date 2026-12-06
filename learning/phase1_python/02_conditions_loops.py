# 02_conditions_loops.py - route tickets and process many tickets

category = "Network"
priority = 1

# --- Conditions: pick a team ---
if category == "Network":
    team = "Network Team"
elif category == "Database":
    team = "DBA Team"
elif category == "Security":
    team = "Security Team"
else:
    team = "Service Desk"

print(f"Category {category} -> {team}")

# --- Combining conditions ---
if priority == 1 and category == "Security":
    print("ALERT: critical security ticket")
elif priority == 1:
    print("High priority, respond within 1 hour")
else:
    print("Normal priority")

# --- A list and a for loop ---
tickets = ["VPN not connecting", "Database timeout", "Password reset", "Server disk full"]
print("Number of tickets:", len(tickets))

for title in tickets:
    print("Processing:", title)

# enumerate gives a counter as well as the item
for index, title in enumerate(tickets, start=1):
    print(f"{index}. {title}")

# --- A while loop ---
open_tickets = 3
while open_tickets > 0:
    print(f"Open tickets left: {open_tickets}")
    open_tickets = open_tickets - 1

print("All tickets handled")