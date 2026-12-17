"""Write one short, flustered text to the boss after oversleeping.

The joke is built from three beats a panicked worker would actually send:
an apology, one ridiculous-but-recognisable detail (attending standup in
a dream, notes and all), and the scramble to make amends.
"""

import os

# Beat one: own it immediately, no throat-clearing.
APOLOGY = "Sorry boss —"

# Beat two: the excuse. Not a stock dead alarm; he was at work, asleep.
EXCUSE = "I attended our 9am standup in a dream and took excellent notes."

# Beat three: the wake-up shock, then the sprint and the bribe.
RECOVERY = "Just woke at 11. Sprinting in, coffees on me."


def build_message() -> str:
    """Assemble the beats into a single text message."""
    return " ".join((APOLOGY, EXCUSE, RECOVERY))


def check_message(message: str) -> None:
    """Fail loudly rather than ship a text outside the gate limits."""
    if not 1 <= len(message) <= 180:
        raise ValueError(f"message is {len(message)} chars, gate allows 1-180")
    if len(message.split()) > 25:
        raise ValueError(f"message is {len(message.split())} words, max is 25")
    if not message.strip():
        raise ValueError("message must not be only white space")


def main() -> None:
    message = build_message()
    check_message(message)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(message)


if __name__ == "__main__":
    main()
