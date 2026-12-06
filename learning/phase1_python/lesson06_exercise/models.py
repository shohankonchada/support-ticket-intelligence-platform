
# models.py
# Ticket and TicketQueue classes

from datetime import datetime

from rules import ROUTING, classify_ticket, get_priority


class Ticket:
    """Represent one support ticket."""

    def __init__(self, ticket_id: int, title: str):
        """Create a ticket and calculate its attributes."""

        self.id = ticket_id
        self.title = title

        self.category = classify_ticket(title)
        self.team = ROUTING.get(self.category, "Service Desk")
        self.priority = get_priority(title)

        self.resolved = False

        # Record ticket creation time
        self.created_at = datetime.now()

    def resolve(self) -> None:
        """Mark the ticket as resolved."""

        self.resolved = True

    def is_urgent(self) -> bool:
        """Check whether the ticket has priority 1."""

        return self.priority == 1

    def escalate(self) -> None:
        """Increase urgency without going below priority 1."""

        self.priority = max(1, self.priority - 1)

    def summary(self) -> str:
        """Return a readable ticket summary with creation time."""

        status = "Resolved" if self.resolved else "Open"

        return (
            f"#{self.id} {self.title} -> {self.team} "
            f"(P{self.priority}, {status}) "
            f"[Created: {self.created_at:%Y-%m-%d %H:%M:%S}]"
        )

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


class TicketQueue:
    """Manage a collection of support tickets."""

    def __init__(self):
        """Initialize an empty ticket queue."""

        self.tickets: list[Ticket] = []

    def add(self, ticket: Ticket) -> None:
        """Add a ticket to the queue."""

        self.tickets.append(ticket)

    def open_tickets(self) -> list[Ticket]:
        """Return all unresolved tickets."""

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
        """Count all tickets assigned to each team."""

        summary = {}

        for ticket in self.tickets:
            summary[ticket.team] = (
                summary.get(ticket.team, 0) + 1
            )

        return summary
