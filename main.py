#!/usr/bin/env python3
"""Print one AI stocks vs Bitcoin call for the make.fun bounty."""

LINE = (
    "AI stocks win the next 12 months: Bitcoin needs believers, AI just "
    "needs every company on Earth to keep paying its electricity bill."
)


def main() -> None:
    # Bounty rule: one line, at most 180 characters.
    assert len(LINE) <= 180, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
