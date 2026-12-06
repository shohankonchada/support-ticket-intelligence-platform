# Your exercise: a keyword-based ticket classifier. Create 02_exercise.py that:

# Has a list of at least 7 ticket titles, including one empty string "".
# Loops over them. If a title is empty, print Skipping empty ticket and 
# use continue to move to the next one.
# Converts each title to lowercase with title.lower(), 
# then uses in to choose a category:
# Network: "vpn", "wifi" or "dns"
# Database: "sql", "database" or "query"
# Security: "password", "phishing" or "virus"
# Infrastructure: "server", "disk" or "cpu"
# anything else: Application
# Prints title -> category for each ticket.
# Counts how many tickets went to each category and prints the counts at the end.
# Bonus: if a title contains "urgent", print Escalating! and 
# use break to stop the loop.

# 02_exercise.py
# Keyword-Based Support Ticket Classifier

# 1. List of ticket titles
ticket_titles = [
    "VPN connection is not working",
    "Database query is running slowly",
    "Password reset required",
    "Server CPU utilization is high",
    "WiFi connection keeps disconnecting",
    "",
    "Disk space is almost full",
    "Application login page is not loading",
    "Urgent DNS failure affecting production"
]

# 2. Initialize category counters
category_counts = {
    "Network": 0,
    "Database": 0,
    "Security": 0,
    "Infrastructure": 0,
    "Application": 0
}

# 3. Loop through ticket titles
for title in ticket_titles:

    # Skip empty ticket titles
    if title == "":
        print("Skipping empty ticket")
        continue

    # Convert title to lowercase
    t = title.lower()

    # 4. Classify tickets using keywords
    if "vpn" in t or "wifi" in t or "dns" in t:
        category = "Network"

    elif "sql" in t or "database" in t or "query" in t:
        category = "Database"

    elif "password" in t or "phishing" in t or "virus" in t:
        category = "Security"

    elif "server" in t or "disk" in t or "cpu" in t:
        category = "Infrastructure"

    else:
        category = "Application"

    # 5. Print ticket title and category
    print(f"{title} -> {category}")

    # 6. Increment category counter
    category_counts[category] += 1

    # 7. Bonus: Escalate urgent tickets
    if "urgent" in t:
        print("Escalating!")
        break

# 8. Print category counts
print("\nTicket Category Summary")
print("-----------------------")

for category, count in category_counts.items():
    print(f"{category}: {count}")
