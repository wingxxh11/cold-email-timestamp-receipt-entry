"""Cold-email subject-line formula entry.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt (160 bytes, 25 words, under the 40-word cap).
Mechanism: a timestamped metric-collapse receipt -- the subject
reads like an incident log line the recipient wants explained.
"""

import os

ENTRY = (
    "Formula: [Name], yesterday [time]: [metric] fell to [n] at "
    "[step]; [fix] inside. Example: Theo, yesterday 9:14: signups "
    "fell to 3 at payment; 2-line fix inside."
)


def main() -> None:
    # Guard the brief's caps before writing: under 40 words total,
    # and the formula/example pair stays in the 90-160 byte band.
    assert len(ENTRY.split()) < 40, "entry must stay under 40 words"
    assert 90 <= len(ENTRY.encode("utf-8")) <= 160, "byte band"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
