# file: flutes/iterator.py:310-311
# asked: {"lines": [310, 311], "branches": []}
# gained: {"lines": [310, 311], "branches": []}

import pytest
from flutes.iterator import Range

def test_range_init_with_start_and_stop():
    r = Range(1, 5)
    assert len(r) == 4
    assert list(r) == [1, 2, 3, 4]

def test_range_init_with_stop():
    r = Range(5)
    assert len(r) == 5
    assert list(r) == [0, 1, 2, 3, 4]

def test_range_init_with_negative_start_and_stop():
    r = Range(-5, -1)
    assert len(r) == 4
    assert list(r) == [-5, -4, -3, -2]

def test_range_init_with_zero_start_and_stop():
    r = Range(0, 0)
    assert len(r) == 0
    assert list(r) == []
