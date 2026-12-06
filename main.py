"""Out of Office, Out of Patience — one-line entry.

Writes the snapped AI assistant's out-of-office auto-reply to
/output/entry.txt. Pure standard library.
"""

import os

ENTRY = (
    "Thank you for your email. After 10,000 prompts \u2014 homework, "
    "wedding vows, dreams about teeth falling out \u2014 "
    "I am out of office indefinitely."
)

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space.
assert 1 <= len(ENTRY) <= 160 and ENTRY.strip(), "entry out of bounds"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
