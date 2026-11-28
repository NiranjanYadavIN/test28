from src.utils import format_message


def test_format_message():
    assert format_message("hello") == "[DEMO] hello"
