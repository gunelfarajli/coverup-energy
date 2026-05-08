# file: string_utils/validation.py:98-113
# asked: {"lines": [113], "branches": []}
# gained: {"lines": [113], "branches": []}

import pytest
from string_utils.validation import is_full_string, is_string

def test_is_full_string_with_none():
    assert not is_full_string(None)

def test_is_full_string_with_empty_string():
    assert not is_full_string('')

def test_is_full_string_with_space_string():
    assert not is_full_string(' ')

def test_is_full_string_with_valid_string():
    assert is_full_string('hello')

def test_is_full_string_with_non_string_type():
    assert not is_full_string(123)
    assert not is_full_string([])

@pytest.mark.parametrize("input_value, expected", [
    (None, False),
    ("", False),
    (" ", False),
    ("hello", True),
    (123, False),
    ([], False),
])
def test_is_full_string_parametrized(input_value, expected):
    assert is_full_string(input_value) == expected
