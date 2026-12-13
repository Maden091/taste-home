#!/usr/bin/env python3
"""Taste of Home: one line, one trick.

Mouth-watering first, humour second, a doable trick third:
kerisik toasted until it smells like burnt coconut candy is a
real rendang move anyone can copy, and the salt-checking
spoonfuls are the part every home cook recognises.
"""

DISH = "Mum's beef rendang: "
TRICK = (
    "toast the kerisik till it smells like burnt coconut candy, "
    "stir it in off the heat till the sauce turns dark and glossy, "
    "then deny the three spoonfuls you ate 'checking the salt.'"
)


def compose() -> str:
    return DISH + TRICK


CHARACTER_BUDGET = 200


def enforce_brief(candidate: str) -> str:
    """One line, no outer padding, inside a safe character budget."""
    if candidate.strip() != candidate or not candidate:
        raise ValueError("output needs real text and no outer padding")
    if any(mark in candidate for mark in ("\n", "\r")):
        raise ValueError("output must stay on a single line")
    if len(candidate) > CHARACTER_BUDGET:
        raise ValueError("output exceeds the character budget")
    return candidate


def main() -> None:
    print(enforce_brief(compose()))


if __name__ == "__main__":
    main()
