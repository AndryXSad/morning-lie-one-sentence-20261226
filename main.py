"""One Sentence: The Lie You Tell Yourself Every Morning.

Design: the most recognizable morning lie is not a grand resolution but the
snooze negotiation, made specific through the escalating alarm labels the
sleeper set the night before — a remembered detail strangers share. One
sentence, well under the 240-character gate.
"""

import os

SENTENCE = (
    "I'll get up on the next alarm \u2014 the one I labeled 'seriously, get up' "
    "last night, right after ignoring the one labeled 'get up' and before "
    "the one labeled 'you're already late.'"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
