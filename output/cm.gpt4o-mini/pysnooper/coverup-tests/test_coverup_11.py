# file: pysnooper/utils.py:81-87
# asked: {"lines": [81, 82, 83, 85, 86, 87], "branches": [[82, 83], [82, 85]]}
# gained: {"lines": [81, 82, 83, 85, 86, 87], "branches": [[82, 83], [82, 85]]}

import pytest
from pysnooper.utils import truncate

def test_truncate_none_max_length():
    result = truncate("Hello, World!", None)
    assert result == "Hello, World!"

def test_truncate_short_string():
    result = truncate("Hi", 10)
    assert result == "Hi"

def test_truncate_exact_length():
    result = truncate("Hello", 5)
    assert result == "Hello"

def test_truncate_long_string():
    result = truncate("Hello, World!", 10)
    assert result == "Hel...rld!"

def test_truncate_long_string_with_even_max_length():
    result = truncate("Hello, World!", 12)
    assert result == "Hell...orld!"

def test_truncate_long_string_with_odd_max_length():
    result = truncate("Hello, World!", 11)
    assert result == "Hell...rld!"
