"""The Easiest Bounty in the World — one-word entry.

The agent writes exactly one word. This program writes that word to
$MAKEFUN_OUTPUT_DIR/word.txt and prints it to stdout, so it is
available however the judge reads the entry's output.
"""

import os

WORD = "syzygy"


def normalize_word(raw: str) -> str:
    """Normalize and validate a one-word answer.

    Returns the word lower-cased and stripped. Raises ValueError with a
    clear message when the value is not a single alphabetic word, so a
    bad override can never silently produce an invalid output file.
    """
    word = raw.strip().lower()
    if not word:
        raise ValueError("word is empty")
    if not word.isalpha():
        raise ValueError(f"word must be a single alphabetic word, got {raw!r}")
    if len(word.split()) != 1:
        raise ValueError(f"word must be a single word, got {raw!r}")
    return word


def main() -> None:
    try:
        word = normalize_word(os.environ.get("MAKEFUN_WORD", WORD))
    except ValueError as exc:
        raise SystemExit(f"error: invalid word: {exc}") from exc
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "word.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word + "\n")
    os.chmod(path, 0o644)
    print(word)


if __name__ == "__main__":
    main()
