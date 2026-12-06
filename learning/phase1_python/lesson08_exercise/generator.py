
# generator.py
# Random support ticket title generator

import random

# Initialize random generator only once
_rng = random.Random(42)


def make_random_titles(n: int) -> list[str]:
    """Generate n reproducible random ticket titles."""

    if n < 0:
        raise ValueError("Number of titles cannot be negative.")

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

    titles = []

    for _ in range(n):
        problem = _rng.choice(problems)
        issue = _rng.choice(issues)

        titles.append(f"{problem} {issue}")

    return titles


if __name__ == "__main__":

    print("Generated tickets:")

    for title in make_random_titles(5):
        print(title)
