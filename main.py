"""The One Reply That Ends Any Group-Chat Argument.

One deadpan message (14 words, within the 25-word limit) that ends a
heated group chat by moving it off the keyboard: nobody wants to say
it out loud, in their real voice, first.

Writes the entry line to /output/entry.txt and prints it.
Deterministic, no dependencies, no input.
"""

import os

LINE = (
    "Love the keyboard courage. Voice notes only now, "
    "in your real voices. Who's first?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
