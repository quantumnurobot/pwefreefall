"""Eugenius: PWE Terminal instant commands (src/freefall/instant.py)."""

from freefall import instant
from freefall.commands import LineParser


def test_open_pwe_terminal():
    for text in ("open PWE terminal", "open the pwe terminal", "Eugenius, open P.W.E. terminal", "pwe", "PWE terminal"):
        assert instant.match(text) == instant.Intent("pwe_open"), text
    lines = instant.plan(instant.Intent("pwe_open"), 1920, 1080)
    assert lines[0] == 'open "edge"'
    assert lines[3] == 'type "https://quantumnurobot.github.io/rea/"'
    assert lines[-1] == "press enter"


def test_pwe_words_go_to_the_terminal_box():
    for text, words in [
        ("PWE top pick", "top pick"),
        ("pwe, five minute chart", "five minute chart"),
        ("P W E start auto", "start auto"),
        ("pee wee skydive", "skydive"),
        ("hey eugenius pwe buy", "buy"),
    ]:
        assert instant.match(text) == instant.Intent("pwe", text=words), text
    assert instant.plan(instant.Intent("pwe", text="top pick"), 800, 600) == [
        "press control+/",
        "wait 250",
        'type "top pick"',
        "press enter",
    ]


def test_pwe_lines_parse_and_other_words_do_not_match():
    p = LineParser()
    for line in instant.plan(instant.Intent("pwe", text='say "hi"'), 800, 600) + instant.plan(
        instant.Intent("pwe_open"), 800, 600
    ):
        assert p.feed(line + "\n"), line
    assert instant.match("pwer bank") is None
    assert instant.match("open powerpoint") == instant.Intent("open", text="powerpoint")
    assert instant.match("pwe " + "x" * 200) is None
