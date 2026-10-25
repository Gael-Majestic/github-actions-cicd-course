"""python -m textstats FILE: print statistics for a text file (or stdin with "-")."""

import sys
from pathlib import Path

from . import reading_time_minutes, top_words, word_count


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python -m textstats FILE|-", file=sys.stderr)
        return 2
    text = sys.stdin.read() if sys.argv[1] == "-" else Path(sys.argv[1]).read_text(encoding="utf-8")
    print(f"words: {word_count(text)}")
    print(f"reading time: {reading_time_minutes(text)} min")
    print("top words: " + ", ".join(f"{w} ({c})" for w, c in top_words(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
