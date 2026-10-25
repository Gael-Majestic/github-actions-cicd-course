"""Tests for the command-line entry point. These were added after the coverage gate in lesson 02
failed the first CI run: the library was tested, but `python -m textstats` was not."""

import io

from textstats.__main__ import main


def run(monkeypatch, capsys, argv, stdin=""):
    monkeypatch.setattr("sys.argv", ["textstats", *argv])
    monkeypatch.setattr("sys.stdin", io.StringIO(stdin))
    code = main()
    return code, capsys.readouterr()


def test_reads_standard_input(monkeypatch, capsys):
    code, out = run(monkeypatch, capsys, ["-"], "ship small changes often, ship them safely")
    assert code == 0
    assert "words: 7" in out.out
    assert "top words: ship (2)" in out.out


def test_reads_a_file(monkeypatch, capsys, tmp_path):
    text_file = tmp_path / "notes.txt"
    text_file.write_text("one two three", encoding="utf-8")
    code, out = run(monkeypatch, capsys, [str(text_file)])
    assert code == 0
    assert "words: 3" in out.out
    assert "reading time: 1 min" in out.out


def test_usage_error_without_an_argument(monkeypatch, capsys):
    code, out = run(monkeypatch, capsys, [])
    assert code == 2
    assert "usage" in out.err
