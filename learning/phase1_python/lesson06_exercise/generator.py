
# generator.py
# Generate random support ticket titles

import random


def make_random_titles(n: int) -> list[str]:
    """Generate n random ticket titles."""

    problems = [
        "VPN",
        "SQL database",
        "Password",
        "Server disk",
        "Excel"
    ]

    issues = [
        "is down",
        "is slow",
        "error",
        "not working"
    ]

    # Make random generation reproducible
    random.seed(42)

    titles = []

    for _ in range(n):
        problem = random.choice(problems)
        issue = random.choice(issues)

        title = f"{problem} {issue}"

        titles.append(title)

    return titles


# Self-test
if __name__ == "__main__":

    print("Generating 5 random tickets:")

    titles = make_random_titles(5)

    for title in titles:
        print(title)
