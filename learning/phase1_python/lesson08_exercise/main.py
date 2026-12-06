
# main.py
# Support Ticket Platform with logging and exception handling

import logging
import os

from models import Ticket, TicketQueue
from exceptions import (
    TicketError,
    TicketNotFoundError
)


# ==========================================
# STEP 1: CONFIGURE LOGGING
# ==========================================

os.makedirs("logs", exist_ok=True)

LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | "
    "%(name)s | %(message)s"
)

def configure_logging(level: int) -> None:
    """Configure logging for console and file."""

    logging.basicConfig(
        level=level,
        format=LOG_FORMAT,
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(
                os.path.join("logs", "app.log"),
                encoding="utf-8"
            )
        ],
        force=True
    )


logger = logging.getLogger(__name__)


# ==========================================
# STEP 2: MAIN APPLICATION
# ==========================================

def main() -> None:
    """Process tickets and display application reports."""

    queue = TicketQueue()

    accepted = 0
    rejected = 0

    ticket_data = [
        (101, "VPN is down"),
        (102, "SQL database is slow"),
        (103, ""),
        (101, "Phishing email received"),
        (-104, "Server disk error"),
        (105, "Password error"),
        (106, "Excel not working")
    ]

    print("\nSupport Ticket Processing")
    print("=========================")

    # Process submitted tickets
    for ticket_id, title in ticket_data:

        try:
            ticket = Ticket(ticket_id, title)
            queue.add(ticket)

            accepted += 1

        except TicketError as error:

            rejected += 1

            logger.warning(
                "Ticket rejected | ID: %r | Reason: %s",
                ticket_id,
                error
            )

    # Resolve one valid ticket
    queue.resolve(102)

    # Test a ticket ID that does not exist
    try:
        queue.resolve(999)

    except TicketNotFoundError as error:
        logger.error("Resolution failed: %s", error)

    # ======================================
    # STEP 3: PRINT OPEN TICKETS
    # ======================================

    print("\nOpen Tickets")
    print("=========================")

    for ticket in queue.open_tickets():
        print(ticket.summary())

    # ======================================
    # STEP 4: TEAM SUMMARY
    # ======================================

    print("\nTeam Summary")
    print("=========================")

    for team, count in queue.summary_by_team().items():
        print(f"{team}: {count}")

    # ======================================
    # STEP 5: FINAL REPORT
    # ======================================

    print("\nProcessing Statistics")
    print("=========================")

    print(f"Accepted: {accepted}, Rejected: {rejected}")


if __name__ == "__main__":

    # Change this to logging.DEBUG for the second run
    # configure_logging(level=logging.INFO)
    
    configure_logging(level=logging.DEBUG)

    main()
