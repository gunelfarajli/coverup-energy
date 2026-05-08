# file: flutes/iterator.py:23-44
# asked: {"lines": [23, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44], "branches": [[35, 36], [35, 37], [38, 39], [38, 43], [40, 38], [40, 41], [43, 0], [43, 44]]}
# gained: {"lines": [23, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44], "branches": [[35, 36], [35, 37], [38, 39], [38, 43], [40, 38], [40, 41], [43, 0], [43, 44]]}

import pytest

from flutes.iterator import chunk

def test_chunk_positive_n():
    result = list(chunk(3, range(10)))
    expected = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9]]
    assert result == expected

def test_chunk_empty_iterable():
    result = list(chunk(3, []))
    expected = []
    assert result == expected

def test_chunk_n_greater_than_iterable_length():
    result = list(chunk(5, range(3)))
    expected = [[0, 1, 2]]
    assert result == expected

def test_chunk_n_equals_zero():
    with pytest.raises(ValueError, match="`n` should be positive"):
        list(chunk(0, range(10)))

def test_chunk_n_negative():
    with pytest.raises(ValueError, match="`n` should be positive"):
        list(chunk(-1, range(10)))

def test_chunk_n_equals_one():
    result = list(chunk(1, range(5)))
    expected = [[0], [1], [2], [3], [4]]
    assert result == expected
