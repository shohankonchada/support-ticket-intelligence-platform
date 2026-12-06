
# exceptions.py
# Custom exceptions for the Support Ticket Platform


class TicketError(Exception):
    """Base exception for ticket-related errors."""
    pass


class InvalidTicketError(TicketError):
    """Raised when ticket information is invalid."""
    pass


class DuplicateTicketError(TicketError):
    """Raised when a ticket ID already exists."""
    pass
