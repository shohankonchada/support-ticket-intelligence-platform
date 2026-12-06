
# main.py - the entry point of the program
import random


from models import Ticket

titles = ["VPN down", "Slow SQL query", "Phishing email", "Disk full", "Excel crash"]


def main() -> None:
    tickets = [Ticket(i, title) for i, title in enumerate(titles, start=1)]
    for t in tickets:
        print(t.summary())

    picked = random.choice(tickets)
    print("Randomly picked for review:", picked.title)


if __name__ == "__main__":
    main()