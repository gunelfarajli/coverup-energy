# file: string_utils/validation.py:159-172
# asked: {"lines": [172], "branches": []}
# gained: {"lines": [172], "branches": []}

import pytest
from string_utils.validation import is_decimal, is_number
from string_utils.errors import InvalidInputError

def test_is_decimal_valid_unsigned():
    assert is_decimal('42.0') is True
    assert is_decimal('3.14') is True

def test_is_decimal_valid_signed():
    assert is_decimal('-42.0') is True
    assert is_decimal('+3.14') is True

def test_is_decimal_invalid():
    assert is_decimal('42') is False
    assert is_decimal('abc') is False
    assert is_decimal('1e3') is False
    assert is_decimal('1 2 3') is False

def test_is_decimal_invalid_input_type():
    with pytest.raises(InvalidInputError):
        is_decimal(42)  # passing an integer instead of a string
    with pytest.raises(InvalidInputError):
        is_decimal(None)  # passing None
