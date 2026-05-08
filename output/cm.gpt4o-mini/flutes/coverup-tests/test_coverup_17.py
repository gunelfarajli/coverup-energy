# file: flutes/iterator.py:164-165
# asked: {"lines": [164, 165], "branches": []}
# gained: {"lines": [164, 165], "branches": []}

import pytest
from flutes.iterator import scanl

def test_scanl_with_initial_value():
    result = list(scanl(lambda x, y: x + y, [1, 2, 3], 0))
    assert result == [0, 1, 3, 6]

def test_scanl_without_initial_value():
    result = list(scanl(lambda x, y: x + y, [1, 2, 3]))
    assert result == [1, 3, 6]

def test_scanl_with_empty_iterable():
    result = list(scanl(lambda x, y: x + y, [], 0))
    assert result == [0]

def test_scanl_with_single_element():
    result = list(scanl(lambda x, y: x + y, [42], 0))
    assert result == [0, 42]

def test_scanl_with_different_function():
    result = list(scanl(lambda x, y: x * y, [1, 2, 3], 1))
    assert result == [1, 1, 2, 6]
