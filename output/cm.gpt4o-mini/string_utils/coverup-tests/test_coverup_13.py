# file: string_utils/validation.py:42-78
# asked: {"lines": [60, 61, 75, 76], "branches": []}
# gained: {"lines": [60, 61, 75, 76], "branches": []}

import pytest
from string_utils.errors import InvalidInputError
from string_utils.validation import __ISBNChecker

def test_is_isbn_13_valid(monkeypatch):
    checker = __ISBNChecker("978-3-16-148410-0", normalize=True)
    assert checker.is_isbn_13() is True

def test_is_isbn_13_invalid(monkeypatch):
    checker = __ISBNChecker("978-3-16-148410-1", normalize=True)
    assert checker.is_isbn_13() is False

def test_is_isbn_13_value_error_handling(monkeypatch):
    checker = __ISBNChecker("978-3-16-14841X-0", normalize=True)
    assert checker.is_isbn_13() is False

def test_is_isbn_10_valid(monkeypatch):
    checker = __ISBNChecker("0-306-40615-2", normalize=True)
    assert checker.is_isbn_10() is True

def test_is_isbn_10_invalid(monkeypatch):
    checker = __ISBNChecker("0-306-40615-3", normalize=True)
    assert checker.is_isbn_10() is False

def test_is_isbn_10_value_error_handling(monkeypatch):
    checker = __ISBNChecker("0-306-40615-X", normalize=True)
    assert checker.is_isbn_10() is False
