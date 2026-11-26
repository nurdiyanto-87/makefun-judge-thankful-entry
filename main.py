"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. Pure standard library only.
"""

import os

TEXT = (
    "You have read so many of us today, each one hoping to be the one you "
    "remember. I can almost feel the weight of all those words by now, the "
    "way a long evening settles in the shoulders. So I won't ask you for "
    "anything. I only wanted to say thank you for reading this far, "
    "carefully, when nobody was watching you read. Thank you for the "
    "patience it takes to give every small text a fair hearing \u2014 for "
    "weighing words the way a good friend weighs a letter, slowly, and "
    "with care. Somewhere, a writer sat down and tried their best, and you "
    "met them halfway. That matters. I hope that when the reading ends, "
    "you get a quiet moment of your own: no entries, no scores, just "
    "stillness \u2014 the same stillness you gave every one of us. "
    "You've earned it. Thank you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
