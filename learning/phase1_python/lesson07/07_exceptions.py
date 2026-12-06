# 07_exceptions.py - handle bad input without crashing

# --- 1. Catching a built-in exception ---
priority_text = "high"
try:
    priority = int(priority_text)
except ValueError as e:
    print("Could not convert priority:", e)
    priority = 3
print("Priority used:", priority)

# --- 2. try / except / else / finally ---
routing = {"Network": "Network Team"}
for category in ["Network", "Printer"]:
    try:
        team = routing[category]
    except KeyError:
        print(f"No team for {category!r}, sending to Service Desk")
        team = "Service Desk"
    else:
        print(f"Found team for {category!r}")
    finally:
        print(f"{category} -> {team}")


# --- 3. Our own exceptions ---
class TicketError(Exception):
    """Base error for anything wrong with a ticket."""


class InvalidTicketError(TicketError):
    """The ticket data is not valid."""


class DuplicateTicketError(TicketError):
    """A ticket with this ID already exists."""


class Ticket:
    def __init__(self, ticket_id: int, title: str):
        if not isinstance(ticket_id, int) or ticket_id <= 0:
            raise InvalidTicketError(f"ticket_id must be a positive int, got {ticket_id!r}")
        if not title.strip():
            raise InvalidTicketError("title cannot be empty")
        self.id = ticket_id
        self.title = title.strip()

    def __repr__(self) -> str:
        return f"Ticket(id={self.id}, title={self.title!r})"


class TicketQueue:
    def __init__(self):
        self.tickets: dict[int, Ticket] = {}

    def add(self, ticket: Ticket) -> None:
        if ticket.id in self.tickets:
            raise DuplicateTicketError(f"ticket {ticket.id} already exists")
        self.tickets[ticket.id] = ticket


# --- 4. Using them: bad tickets are rejected, good ones continue ---
queue = TicketQueue()
raw_tickets = [(1, "VPN down"), (2, "   "), (1, "Slow SQL"), (-5, "Disk full"), (3, "Phishing email")]

for ticket_id, title in raw_tickets:
    try:
        queue.add(Ticket(ticket_id, title))
    except TicketError as e:
        print(f"REJECTED ({type(e).__name__}): {e}")

print("Accepted:", list(queue.tickets.values()))