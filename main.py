#!/usr/bin/env python3
"""One line about home cooking: the dish, the trick, the denial.

The entry is a single sentence, so the program is deliberately
small: assemble the sentence from its three beats, sanity-check
it, and print it. Nothing is read from disk or the network.
"""

# Beat one names the dish; beat two is the copyable move (kerisik
# toasted dark, folded in off the heat); beat three is the joke
# every home cook recognises from their own kitchen.
OPENING = "Mum's beef rendang: toast the kerisik till it smells "
MIDDLE = "like burnt coconut candy, stir it in off the heat till "
ENDING = (
    "the sauce turns dark and glossy, then deny the three "
    "spoonfuls you ate 'checking the salt.'"
)

MAX_CHARS = 200


def build_line() -> str:
    """Join the three beats into the finished sentence."""
    return OPENING + MIDDLE + ENDING


def check_line(line: str) -> str:
    """Guard: real text, no outer padding, one line, in budget."""
    if not line or line != line.strip():
        raise ValueError("line must not be empty or padded")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("line exceeds the character budget")
    return line


def run() -> int:
    print(check_line(build_line()))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
