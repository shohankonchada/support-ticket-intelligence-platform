# models.py - the Ticket data model
from datetime import datetime

from rules import classify_ticket, route_ticket


class Ticket:
    """One support ticket."""

    def __init__(self, ticket_id: int, title: str):
        self.id = ticket_id
        self.title = title
        self.category = classify_ticket(title)
        self.team = route_ticket(self.category)
        self.created_at = datetime.now()

    def summary(self) -> str:
        time_text = self.created_at.strftime("%Y-%m-%d %H:%M")
        return f"#{self.id} {self.title} -> {self.team} (created {time_text})"