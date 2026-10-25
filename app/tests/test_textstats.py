import pytest

from textstats import reading_time_minutes, top_words, word_count, words


def test_words_ignore_punctuation_and_case():
    assert words("Hello, hello! It's CI.") == ["hello", "hello", "it's", "ci"]


def test_word_count():
    assert word_count("") == 0
    assert word_count("one two  three\nfour") == 4


def test_top_words_are_stable():
    text = "b a c a b a"
    assert top_words(text, 2) == [("a", 3), ("b", 2)]
    assert top_words("x y", 5) == [("x", 1), ("y", 1)]  # tie broken alphabetically


@pytest.mark.parametrize(("count", "minutes"), [(0, 0), (1, 1), (200, 1), (201, 2), (1000, 5)])
def test_reading_time_rounds_up(count, minutes):
    assert reading_time_minutes("word " * count) == minutes


def test_reading_time_rejects_bad_speed():
    with pytest.raises(ValueError):
        reading_time_minutes("text", words_per_minute=0)
