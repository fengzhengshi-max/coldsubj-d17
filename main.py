"""Write a reusable cold-email subject-line formula plus a filled example.

Slots (name, number, result, company, timeframe, cost/pain) refill for any
recipient or offer; the example shows the specific, low-effort promise a
busy stranger would open. Total stays under 40 words / 280 characters.
"""

import os

ENTRY = (
    "Formula: [Name], [number] [result] for [company] in [timeframe] "
    "without [cost/pain]?\n"
    "Example: Maya, 11 extra demos for Loopwork in 30 days without another SDR?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
