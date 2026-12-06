
# models.py
# Ticket and TicketQueue classes with logging

import logging
from datetime import datetime

from rules import classify_ticket, get_priority, route_ticket
from exceptions import (
    InvalidTicketError,
    DuplicateTicketError,
    TicketNotFoundError
)


# Create a module-level logger
logger = logging.getLogger(__name__)


class Ticket:
    """Represent one support ticket."""

    def __init__(self, ticket_id: int, title: str):
        """Initialize and validate a support ticket."""

        if type(ticket_id) is not int or ticket_id <= 0:
            raise InvalidTicketError(
                f"Ticket ID must be a positive integer. "
                f"Received: {ticket_id!r}"
            )

        if not isinstance(title, str) or not title.strip():
            raise InvalidTicketError(
                "Ticket title cannot be empty or spaces."
            )

        self.id = ticket_id
        self.title = title

        self.category = classify_ticket(title)
        self.team = route_ticket(self.category)
        self.priority = get_priority(title)

        self.resolved = False
        self.created_at = datetime.now()

        logger.debug(
            "Ticket %s created | Category: %s | Team: %s | Priority: %s",
            self.id,
            self.category,
            self.team,
            self.priority
        )

    def resolve(self) -> None:
        """Mark the ticket as resolved."""

        self.resolved = True

    def is_urgent(self) -> bool:
        """Check whether ticket priority is 1."""

        return self.priority == 1

    def escalate(self) -> None:
        """Increase urgency without going below priority 1."""

        self.priority = max(1, self.priority - 1)

    def summary(self) -> str:
        """Return a readable ticket summary."""

        status = "Resolved" if self.resolved else "Open"

        return (
            f"#{self.id} {self.title} -> {self.team} "
            f"(P{self.priority}, {status}) "
            f"[Created: {self.created_at:%Y-%m-%d %H:%M:%S}]"
        )

    def __repr__(self) -> str:
        """Return a developer-friendly representation."""

        return (
            f"Ticket(id={self.id}, "
            f"title={self.title!r}, "
            f"category={self.category!r}, "
            f"team={self.team!r}, "
            f"priority={self.priority}, "
            f"resolved={self.resolved})"
        )


class TicketQueue:
    """Manage support tickets using a dictionary."""

    def __init__(self):
        """Initialize an empty ticket queue."""

        self.tickets: dict[int, Ticket] = {}

    def add(self, ticket: Ticket) -> None:
        """Add a ticket and reject duplicate IDs."""

        if ticket.id in self.tickets:
            raise DuplicateTicketError(
                f"Ticket ID {ticket.id} already exists."
            )

        self.tickets[ticket.id] = ticket

        logger.info(
            "Ticket %s added to queue | Team: %s",
            ticket.id,
            ticket.team
        )

    def open_tickets(self) -> list[Ticket]:
        """Return all unresolved tickets."""

        return [
            ticket
            for ticket in self.tickets.values()
            if not ticket.resolved
        ]

    def by_team(self, team: str) -> list[Ticket]:
        """Return tickets assigned to a specific team."""

        return [
            ticket
            for ticket in self.tickets.values()
            if ticket.team == team
        ]

    def summary_by_team(self) -> dict[str, int]:
        """Count tickets assigned to each team."""

        summary = {}

        for ticket in self.tickets.values():
            summary[ticket.team] = (
                summary.get(ticket.team, 0) + 1
            )

        return summary

    def resolve(self, ticket_id: int) -> None:
        """Resolve a ticket or raise TicketNotFoundError."""

        if ticket_id not in self.tickets:
            raise TicketNotFoundError(
                f"Ticket ID {ticket_id} was not found."
            )

        ticket = self.tickets[ticket_id]
        ticket.resolve()

        logger.info(
            "Ticket %s resolved successfully",
            ticket_id
        )
