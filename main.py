"""Santa's one-line excuse for delivering the wrong gift.

Entry for the make.fun Santa wrong-gift bounty. Running this module
prints the single entry line and, when possible, also writes it to
/output/entry.txt for the bounty runner to collect.
"""

import os

# Bounty gate: the entry line must stay under 200 characters.
LINE = "Ho ho ho, sorry, kiddo — the elves sorted this year's gifts by 'vibes,' and yours apparently screamed novelty socks."
assert len(LINE) < 200, f"entry line too long: {len(LINE)} >= 200"


def main():
    """Print the entry line and mirror it to /output/entry.txt."""
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Output directory is best-effort; stdout is the entry itself.
        pass


if __name__ == "__main__":
    main()
