
# generator.py
# Random support ticket title generator

import random


# Create one random generator with a fixed seed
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

        title = f"{problem} {issue}"

        titles.append(title)

    return titles


# Self-test
if __name__ == "__main__":

    print("Generated ticket titles:")

    for title in make_random_titles(5):
        print(title)

    print("\nGenerating another batch:")

    for title in make_random_titles(3):
        print(title)
