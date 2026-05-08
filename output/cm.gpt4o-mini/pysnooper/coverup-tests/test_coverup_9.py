# file: pysnooper/utils.py:62-64
# asked: {"lines": [62, 64], "branches": []}
# gained: {"lines": [62, 64], "branches": []}

import pytest
import re
from pysnooper.utils import normalize_repr, DEFAULT_REPR_RE

def test_normalize_repr_with_memory_address():
    item_repr = "<SomeObject> at 0x12345678"
    expected = "<SomeObject>"
    result = normalize_repr(item_repr)
    assert result == expected

def test_normalize_repr_without_memory_address():
    item_repr = "<SomeObject>"
    expected = "<SomeObject>"
    result = normalize_repr(item_repr)
    assert result == expected

def test_normalize_repr_with_multiple_memory_addresses():
    item_repr = "<SomeObject> at 0x12345678 and <AnotherObject> at 0x87654321"
    expected = "<SomeObject> and <AnotherObject>"
    result = normalize_repr(item_repr)
    assert result == expected
