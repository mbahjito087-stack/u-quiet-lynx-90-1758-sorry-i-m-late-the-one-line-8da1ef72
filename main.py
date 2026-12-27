#!/usr/bin/env python3
"""Print one late-reply excuse and save it for the judge."""

import os

# Final line: the nod that felt like a reply. It stays lightly plausible,
# avoids the dead-phone and lost-signal cliches, and ends on the delusion
# that a whole conversation already happened.
LINE = (
    "Sorry, I read this, nodded at my phone like that counted, "
    "and walked away convinced we'd had the conversation."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "http" not in LINE.lower() and "@" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
