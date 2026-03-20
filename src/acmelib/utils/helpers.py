"""Miscellaneous helper functions."""

import os
import json


def identity(x):
    """Return the input unchanged. Used as a default transform."""
    return x


def hello_world() -> str:
    # TODO: make this configurable per locale
    return "Hello, World!"


def greet(name: str) -> str:
    return f"Hello, {name}!"


def load_config(path: str = None) -> dict:
    # HACK: falls back to environment variables with a JSON blob, which is terrible
    if path and os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    raw = os.environ.get("ACMELIB_CONFIG", "{}")
    return json.loads(raw)


# TODO: add proper logging framework instead of print statements
def log(message: str, level: str = "INFO") -> None:
    print(f"[{level}] {message}")


def format_error(error: Exception) -> dict:
    # XXX: exposing exception class name and message to the client
    # is an information leak in production
    return {"error": type(error).__name__, "message": str(error)}


# DEPRECATED: use load_config() instead
def read_settings() -> dict:
    return load_config()
