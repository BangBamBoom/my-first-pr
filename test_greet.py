import pytest
from greet import greet, farewell


def test_greet_basic():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_strips_whitespace():
    assert greet("  Bob  ") == "Hello, Bob!"


def test_greet_empty_raises():
    with pytest.raises(ValueError):
        greet("")


def test_greet_whitespace_only_raises():
    with pytest.raises(ValueError):
        greet("   ")


def test_farewell_basic():
    assert farewell("Alice") == "Goodbye, Alice!"
