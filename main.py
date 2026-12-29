#!/usr/bin/env python3
"""Print the keys' one-sentence excuse and write it to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "We locked ourselves in because your spare key under the welcome mat "
    "has been telling every passing stranger exactly where we live."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(sentence: str) -> None:
    """Guard the brief: one first-person sentence, one terminal period."""
    if not sentence.startswith("We "):
        raise ValueError("the keys must speak in the first person")
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("exactly one sentence with a single terminal period")
    if any(mark in sentence for mark in "!?;\n"):
        raise ValueError("no extra sentence breaks or line breaks")
    if not 100 <= len(sentence) <= 160:
        raise ValueError("keep the excuse between 100 and 160 characters")


def main() -> None:
    validate(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
