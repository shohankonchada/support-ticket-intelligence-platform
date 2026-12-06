
# main.py
# Support Ticket Platform with exception handling

from models import Ticket, TicketQueue

from exceptions import (
    TicketError,
    InvalidTicketError,
    DuplicateTicketError
)


def main() -> None:
    """Process tickets safely and display queue statistics."""

    queue = TicketQueue()

    accepted = 0
    rejected = 0

    # Mix valid and invalid ticket submissions
    ticket_data = [
        (101, "VPN is down"),
        (102, "SQL database is slow"),
        (103, ""),
        (101, "Phishing email received"),
        (-104, "Server disk error"),
        (105, "Password error"),
        (106, "Excel not working")
    ]

    print("Support Ticket Processing")
    print("=========================")

    # Process every submitted ticket
    for ticket_id, title in ticket_data:

        try:
            # Create a ticket object
            ticket = Ticket(ticket_id, title)

            # Add ticket to queue
            queue.add(ticket)

            accepted += 1

            print(f"ACCEPTED: {ticket.summary()}")

        except TicketError as error:

            rejected += 1

            print(f"REJECTED: {error}")

    # Test resolving a ticket that does not exist
    print("\nTesting missing ticket resolution:")
    
    try:
        queue.resolve(999)

    except KeyError as error:
        print(f"ERROR: {error}")

    # Display open tickets
    print("\nOpen Tickets")
    print("=========================")

    for ticket in queue.open_tickets():
        print(ticket.summary())

    # Display team-wise summary
    print("\nTeam Summary")
    print("=========================")

    for team, count in queue.summary_by_team().items():
        print(f"{team}: {count}")

    # Display final processing statistics
    print("\nProcessing Statistics")
    print("=========================")

    print(f"Accepted: {accepted}, Rejected: {rejected}")


if __name__ == "__main__":
    main()
