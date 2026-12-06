# Your exercise. Create 05_exercise.py:

# Copy your classify_ticket, get_priority and ROUTING from 1.4.
# Write a Ticket class whose __init__ takes only ticket_id and title, and calculates category, team and priority itself by calling your functions. resolved starts as False.
# Add methods: resolve(), is_urgent(), summary() and __repr__().
# Add escalate(): lowers the priority number by 1 (P3 → P2 → P1) but never below 1.
# Write a TicketQueue class with add(), open_tickets(), by_team(team: str) -> list[Ticket], and summary_by_team() -> dict[str, int].
# In the main part: create 6 tickets, add them to a queue, resolve 2, escalate one P3 ticket twice and then a third time (show it stays at 1), and print the open tickets and the team summary.




# 05_exercise.py
# Support Ticket Intelligence Platform
# Object-Oriented Programming

# ==========================================
# STEP 1: ROUTING CONFIGURATION
# ==========================================

ROUTING = {
    "Network": "Network Team",
    "Database": "DBA Team",
    "Security": "Security Team",
    "Infrastructure": "Infrastructure Team",
    "Application": "Application Support Team",
    "Unknown": "Service Desk"
}


# ==========================================
# STEP 2: CLASSIFICATION FUNCTION
# ==========================================

def classify_ticket(title: str) -> str:
    """Classify a ticket based on keywords."""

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


# ==========================================
# STEP 3: PRIORITY FUNCTION
# ==========================================

def get_priority(title: str) -> int:
    """Calculate ticket priority based on keywords."""

    t = title.lower()

    if "urgent" in t or "down" in t or "outage" in t:
        return 1

    if "slow" in t or "error" in t:
        return 2

    return 3


# ==========================================
# STEP 4: TICKET CLASS
# ==========================================

class Ticket:
    """Represent one support ticket."""

    def __init__(self, ticket_id: int, title: str):
        """Initialize a ticket and calculate its attributes."""

        self.id = ticket_id
        self.title = title

        # Calculate attributes automatically
        self.category = classify_ticket(title)
        self.team = ROUTING.get(self.category, "Service Desk")
        self.priority = get_priority(title)

        # New tickets start unresolved
        self.resolved = False

    def resolve(self) -> None:
        """Mark the ticket as resolved."""

        self.resolved = True

    def is_urgent(self) -> bool:
        """Check whether the ticket has priority 1."""

        return self.priority == 1

    def summary(self) -> str:
        """Return a readable ticket summary."""

        status = "Resolved" if self.resolved else "Open"

        return (
            f"#{self.id} {self.title} -> {self.team} "
            f"(Priority {self.priority}, {status})"
        )

    def escalate(self) -> None:
        """Increase urgency by lowering priority number, minimum 1."""

        self.priority = max(1, self.priority - 1)

    def __repr__(self) -> str:
        """Return a developer-friendly ticket representation."""

        return (
            f"Ticket(id={self.id}, "
            f"title={self.title!r}, "
            f"category={self.category!r}, "
            f"team={self.team!r}, "
            f"priority={self.priority}, "
            f"resolved={self.resolved})"
        )


# ==========================================
# STEP 5: TICKET QUEUE CLASS
# ==========================================

class TicketQueue:
    """Manage a collection of support tickets."""

    def __init__(self):
        """Create an empty ticket queue."""

        self.tickets: list[Ticket] = []

    def add(self, ticket: Ticket) -> None:
        """Add a ticket to the queue."""

        self.tickets.append(ticket)

    def open_tickets(self) -> list[Ticket]:
        """Return all tickets that are not resolved."""

        return [
            ticket
            for ticket in self.tickets
            if not ticket.resolved
        ]

    def by_team(self, team: str) -> list[Ticket]:
        """Return tickets assigned to a particular team."""

        return [
            ticket
            for ticket in self.tickets
            if ticket.team == team
        ]

    def summary_by_team(self) -> dict[str, int]:
        """Return the number of tickets assigned to each team."""

        summary = {}

        for ticket in self.tickets:
            summary[ticket.team] = (
                summary.get(ticket.team, 0) + 1
            )

        return summary


# ==========================================
# STEP 6: MAIN PROGRAM
# ==========================================

# Create a ticket queue
queue = TicketQueue()

# Create six ticket objects
ticket1 = Ticket(101, "VPN connection outage urgent")
ticket2 = Ticket(102, "SQL query running slow")
ticket3 = Ticket(103, "Phishing email received")
ticket4 = Ticket(104, "Server is down")
ticket5 = Ticket(105, "Application login failure")
ticket6 = Ticket(106, "WiFi connection issue")

# Add tickets to the queue
queue.add(ticket1)
queue.add(ticket2)
queue.add(ticket3)
queue.add(ticket4)
queue.add(ticket5)
queue.add(ticket6)

print("All tickets created:")
for ticket in queue.tickets:
    print(ticket.summary())


# ==========================================
# STEP 7: RESOLVE TWO TICKETS
# ==========================================

ticket2.resolve()
ticket3.resolve()

print("\nResolved two tickets:")
print(ticket2.summary())
print(ticket3.summary())


# ==========================================
# STEP 8: ESCALATE A P3 TICKET
# ==========================================

# Ticket 105 starts at P3
print("\nEscalation demonstration:")

print("Initial priority:", ticket5.priority)

ticket5.escalate()
print("After first escalation:", ticket5.priority)

ticket5.escalate()
print("After second escalation:", ticket5.priority)

ticket5.escalate()
print("After third escalation:", ticket5.priority)

print("Is urgent?", ticket5.is_urgent())


# ==========================================
# STEP 9: PRINT OPEN TICKETS
# ==========================================

print("\nOpen Tickets:")
print("----------------")

for ticket in queue.open_tickets():
    print(ticket.summary())


# ==========================================
# STEP 10: TEAM-WISE SUMMARY
# ==========================================

print("\nTicket Summary by Team:")
print("-----------------------")

for team, count in queue.summary_by_team().items():
    print(f"{team}: {count}")


# ==========================================
# STEP 11: FILTER TICKETS BY TEAM
# ==========================================

print("\nNetwork Team Tickets:")
print("---------------------")

for ticket in queue.by_team("Network Team"):
    print(ticket.summary())
