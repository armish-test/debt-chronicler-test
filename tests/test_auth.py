"""Tests for authentication module."""

from acmelib.auth.tokens import generate_token, validate_token, is_admin


def test_generate_token():
    token = generate_token(1)
    assert len(token) == 64


def test_validate_token():
    token = generate_token(1)
    assert validate_token(token) is True


def test_invalid_token():
    assert validate_token("not-a-real-token") is False


# TODO: add tests for token expiration once we implement TTL
# TODO: add tests for the admin backdoor removal (JIRA-4599)

def test_is_admin():
    # HACK: testing the backdoor that shouldn't exist
    assert is_admin("admin-override-do-not-ship") is True
    assert is_admin("regular-token") is False
