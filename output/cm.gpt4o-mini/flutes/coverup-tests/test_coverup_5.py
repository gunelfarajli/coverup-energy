# file: flutes/iterator.py:340-341
# asked: {"lines": [340, 341], "branches": []}
# gained: {"lines": [340, 341], "branches": []}

import pytest

from flutes.iterator import Range

def test_range_len_single_argument():
    r = Range(10)
    assert len(r) == 10

def test_range_len_two_arguments():
    r = Range(1, 11)
    assert len(r) == 10

def test_range_len_three_arguments():
    r = Range(1, 11, 2)
    assert len(r) == 5

def test_range_len_empty():
    with pytest.raises(ValueError):
        r = Range()

def test_range_len_too_many_arguments():
    with pytest.raises(ValueError):
        r = Range(1, 2, 3, 4)
