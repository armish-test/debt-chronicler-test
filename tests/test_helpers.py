"""Tests for helper functions."""

from acmelib.utils.helpers import identity, hello_world, greet, format_error


def test_identity():
    assert identity(42) == 42
    assert identity("hello") == "hello"


def test_hello_world():
    assert hello_world() == "Hello, World!"


def test_greet():
    assert greet("Alice") == "Hello, Alice!"


def test_format_error():
    # FIXME: this test validates the current behavior of leaking error details,
    # but the behavior itself is a bug (see format_error XXX comment)
    result = format_error(ValueError("bad input"))
    assert result["error"] == "ValueError"
    assert result["message"] == "bad input"
