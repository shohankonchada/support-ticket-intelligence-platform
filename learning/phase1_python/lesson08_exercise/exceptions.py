
# exceptions.py
# Custom exceptions for ticket management


class TicketError(Exception):
    """Base exception for ticket-related errors."""
    pass


class InvalidTicketError(TicketError):
    """Raised when ticket information is invalid."""
    pass


class DuplicateTicketError(TicketError):
    """Raised when a ticket ID already exists."""
    pass


class TicketNotFoundError(TicketError):
    """Raised when a requested ticket cannot be found."""
    pass
