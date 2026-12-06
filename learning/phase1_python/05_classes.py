# 05_classes.py - a Ticket class and a queue of tickets

class Ticket:
    """One IT support ticket."""

    def __init__(self, ticket_id: int, title: str, category: str = "Unknown", priority: int = 3):
        self.ticket_id = ticket_id
        self.title = title
        self.category = category
        self.priority = priority
        self.resolved = False          # every new ticket starts open

    def resolve(self) -> None:
        """Mark this ticket as resolved."""
        self.resolved = True

    def is_urgent(self) -> bool:
        """Return True if this is a priority-1 ticket."""
        return self.priority == 1

    def summary(self) -> str:
        status = "Resolved" if self.resolved else "Open"
        return f"#{self.ticket_id} {self.title} [{self.category}] P{self.priority} - {status}"

    def __repr__(self) -> str:
        return f"Ticket(id={self.ticket_id}, title={self.title!r})"


class TicketQueue:
    """Holds many tickets."""

    def __init__(self):
        self.tickets = []

    def add(self, ticket: Ticket) -> None:
        self.tickets.append(ticket)

    def open_tickets(self) -> list[Ticket]:
        return [t for t in self.tickets if not t.resolved]

    def count(self) -> int:
        return len(self.tickets)


# --- Using the classes ---
t1 = Ticket(101, "VPN not connecting", "Network", 1)
t2 = Ticket(102, "Slow SQL report", "Database", 2)
t3 = Ticket(103, "Excel crashes")          # uses default category and priority

print(t1.title)
print(t3.category, t3.priority)
print(t1.is_urgent(), t2.is_urgent())
print(t1)                                  # uses __repr__

t2.resolve()
print(t2.summary())

queue = TicketQueue()
for t in [t1, t2, t3]:
    queue.add(t)

print("Total tickets:", queue.count())
print("Open tickets:", queue.open_tickets())
for t in queue.open_tickets():
    print(t.summary())