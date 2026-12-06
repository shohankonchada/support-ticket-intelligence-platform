
# main.py
# Main Support Ticket Intelligence Platform

from models import Ticket, TicketQueue
from generator import make_random_titles


def main() -> None:
    """Generate tickets, process them and display results."""

    # Step 1: Create an empty ticket queue
    queue = TicketQueue()

    # Step 2: Generate 10 random ticket titles
    titles = make_random_titles(10)

    print("Generated Support Tickets")
    print("=========================")

    # Step 3: Create and add tickets using a loop
    for ticket_id, title in enumerate(titles, start=1):

        ticket = Ticket(ticket_id, title)

        queue.add(ticket)

        print(ticket.summary())

    # Step 4: Print open tickets
    print("\nOpen Tickets")
    print("=========================")

    for ticket in queue.open_tickets():
        print(ticket.summary())

    # Step 5: Print team-wise summary
    print("\nTicket Summary by Team")
    print("=========================")

    summary = queue.summary_by_team()

    for team, count in summary.items():
        print(f"{team}: {count}")

    # Step 6: Print total ticket count
    print("\nTotal Tickets:", len(queue.tickets))

    print("Open Tickets:", len(queue.open_tickets()))


if __name__ == "__main__":
    main()
