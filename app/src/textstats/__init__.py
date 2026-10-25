"""textstats: small text statistics. It is the sample project the course's workflows build and test."""

from __future__ import annotations

import re
from collections import Counter

__version__ = "1.0.0"

WORD = re.compile(r"[A-Za-z']+")


def words(text: str) -> list[str]:
    """Lower-case words, ignoring punctuation and numbers."""
    return [w.lower().strip("'") for w in WORD.findall(text) if w.strip("'")]


def word_count(text: str) -> int:
    return len(words(text))


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    """The n most frequent words; ties are broken alphabetically so the result is stable."""
    counts = Counter(words(text))
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def reading_time_minutes(text: str, words_per_minute: int = 200) -> int:
    """Whole minutes needed to read the text, rounded up; at least 1 for non-empty text."""
    if words_per_minute <= 0:
        raise ValueError("words_per_minute must be positive")
    count = word_count(text)
    return 0 if count == 0 else -(-count // words_per_minute)
