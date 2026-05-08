# file: flutes/iterator.py:278-279
# asked: {"lines": [278, 279], "branches": []}
# gained: {"lines": [278, 279], "branches": []}

import pytest
from typing import List
from flutes.iterator import LazyList

@pytest.fixture
def lazy_list():
    return LazyList(range(10))

def test_getitem_slice(lazy_list):
    result = lazy_list[2:5]
    expected = [2, 3, 4]
    assert result == expected
    assert isinstance(result, list)

def test_getitem_slice_empty(lazy_list):
    result = lazy_list[5:5]
    expected = []
    assert result == expected
    assert isinstance(result, list)

def test_getitem_slice_full(lazy_list):
    result = lazy_list[:]
    expected = list(range(10))
    assert result == expected
    assert isinstance(result, list)
