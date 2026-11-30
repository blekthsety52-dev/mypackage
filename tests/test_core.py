"""Tests for mypackage.core."""

import pytest

from mypackage.core import add, greet


def test_greet_returns_welcome_message() -> None:
    assert greet("Ada") == "Hello, Ada! Welcome to mypackage."


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (1, 2, 3),
        (-1, 1, 0),
        (0, 0, 0),
        (100, 200, 300),
    ],
)
def test_add(a: int, b: int, expected: int) -> None:
    assert add(a, b) == expected