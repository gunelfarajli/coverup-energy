# file: pysnooper/utils.py:90-95
# asked: {"lines": [90, 91, 92, 93, 95], "branches": [[91, 93], [91, 95]]}
# gained: {"lines": [90, 91, 92, 93, 95], "branches": [[91, 93], [91, 95]]}

import pytest
from pysnooper.utils import ensure_tuple

def test_ensure_tuple_with_iterable():
    result = ensure_tuple([1, 2, 3])
    assert result == (1, 2, 3)

def test_ensure_tuple_with_string():
    result = ensure_tuple("test")
    assert result == ("test",)

def test_ensure_tuple_with_non_iterable():
    result = ensure_tuple(42)
    assert result == (42,)

def test_ensure_tuple_with_empty_iterable():
    result = ensure_tuple([])
    assert result == ()

def test_ensure_tuple_with_tuple():
    result = ensure_tuple((1, 2, 3))
    assert result == (1, 2, 3)
