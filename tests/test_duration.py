import pytest

from duration import format_duration, parse_duration


def test_parse_simple():
    assert parse_duration("2h") == 7200
    assert parse_duration("90s") == 90


def test_format():
    assert format_duration(5400) == "1h30m"


def test_not_a_duration():
    with pytest.raises(ValueError):
        parse_duration("abc")


def test_parse_minutes():
    assert parse_duration("1h30m") == 5400
