# file: string_utils/validation.py:83-95
# asked: {"lines": [83, 95], "branches": []}
# gained: {"lines": [83, 95], "branches": []}

import pytest

from string_utils.validation import is_string

def test_is_string_with_valid_string():
    assert is_string('foo') is True

def test_is_string_with_empty_string():
    assert is_string('') is True

def test_is_string_with_non_string_bytes():
    assert is_string(b'foo') is False

def test_is_string_with_integer():
    assert is_string(123) is False

def test_is_string_with_float():
    assert is_string(123.45) is False

def test_is_string_with_none():
    assert is_string(None) is False

def test_is_string_with_list():
    assert is_string(['foo']) is False

def test_is_string_with_dict():
    assert is_string({'key': 'value'}) is False
