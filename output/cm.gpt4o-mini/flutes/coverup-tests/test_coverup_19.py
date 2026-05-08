# file: flutes/iterator.py:208-227
# asked: {"lines": [227], "branches": []}
# gained: {"lines": [227], "branches": []}

import pytest
from flutes.iterator import scanr, scanl

def test_scanr_with_initial_value():
    result = scanr(lambda x, y: x + y, [1, 2, 3, 4], 0)
    assert result == [10, 9, 7, 4, 0]

def test_scanr_without_initial_value():
    result = scanr(lambda s, x: x + s, ['a', 'b', 'c', 'd'])
    assert result == ['abcd', 'bcd', 'cd', 'd']

def test_scanr_empty_iterable():
    result = scanr(lambda x, y: x + y, [], 0)
    assert result == [0]

def test_scanr_single_element():
    result = scanr(lambda x, y: x + y, [42])
    assert result == [42]

def test_scanr_with_different_function():
    result = scanr(lambda x, y: x * y, [1, 2, 3, 4], 1)
    assert result == [24, 24, 12, 4, 1]

def test_scanr_with_non_callable():
    with pytest.raises(TypeError):
        scanr(None, [1, 2, 3])

def test_scanr_with_non_iterable():
    with pytest.raises(TypeError):
        scanr(lambda x, y: x + y, 123)

@pytest.fixture(autouse=True)
def cleanup():
    yield
    # Any necessary cleanup can be done here
