"""Santa's one-line excuse for delivering the wrong gift."""

import os

LINE = "Ho ho ho, sorry, kiddo — the elves sorted this year's gifts by 'vibes,' and yours apparently screamed novelty socks."


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
