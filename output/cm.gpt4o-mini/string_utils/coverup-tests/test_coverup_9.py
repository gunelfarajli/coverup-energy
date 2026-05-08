# file: string_utils/validation.py:641-657
# asked: {"lines": [656, 657], "branches": []}
# gained: {"lines": [656, 657], "branches": []}

import pytest
from string_utils.validation import is_isbn
from string_utils.errors import InvalidInputError

def test_is_isbn_10_valid():
    assert is_isbn('0306406152') is True
    assert is_isbn('0-306-40615-2') is True
    assert is_isbn('0306406152', normalize=False) is True

def test_is_isbn_10_invalid():
    assert is_isbn('0306406153') is False
    assert is_isbn('0-306-40615-3') is False
    assert is_isbn('invalid_isbn') is False

def test_is_isbn_13_valid():
    assert is_isbn('9780306406157') is True
    assert is_isbn('978-0-306-40615-7') is True
    assert is_isbn('9780306406157', normalize=False) is True

def test_is_isbn_13_invalid():
    assert is_isbn('9780306406158') is False
    assert is_isbn('978-0-306-40615-8') is False
    assert is_isbn('invalid_isbn') is False

def test_is_isbn_invalid_input():
    with pytest.raises(InvalidInputError):
        is_isbn(None)
    with pytest.raises(InvalidInputError):
        is_isbn(12345)
