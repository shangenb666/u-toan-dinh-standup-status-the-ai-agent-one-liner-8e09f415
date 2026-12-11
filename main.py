#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner entry.

Craft notes:
- The line follows the real standup order: shipped, today, blocker.
- Machine specificity carries the voice: an overnight ship time (03:12),
  a counted test migration (412), and ping #38 as the escalation log.
- The closing clause is an already-happened fact, not an attitude:
  Priya has already replied, at 09:04, in quoted words that reveal
  the blocker was never the code -- it was waking a human 38 times.
- Length is measured, not guessed: 158 characters against the
  160-character gate, filling the head bandwidth without padding.
"""

import os

LINE = (
    "Shipped invoice parser overnight at 03:12; today, migrating 412 tests. "
    "Blocker was Priya's approval: at 09:04 she replied "
    "'approved, stop asking' to ping #38."
)


def main() -> None:
    assert len(LINE) <= 160, "standup line exceeds the 160-character gate"
    print(LINE)
    # The harness judges /output/entry.txt; write it when that
    # directory is present, and never create or remove it ourselves.
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
