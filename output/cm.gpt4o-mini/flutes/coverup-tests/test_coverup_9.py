# file: flutes/iterator.py:275-276
# asked: {"lines": [275, 276], "branches": []}
# gained: {"lines": [275, 276], "branches": []}

import pytest
from flutes.iterator import LazyList

@pytest.fixture
def lazy_list():
    return LazyList(range(10))

def test_getitem_int(lazy_list):
    # Test accessing an item by index
    assert lazy_list[0] == 0
    assert lazy_list[5] == 5
    assert lazy_list[9] == 9

def test_getitem_out_of_bounds(lazy_list):
    # Test accessing an out-of-bounds index
    with pytest.raises(IndexError):
        _ = lazy_list[10]

def test_getitem_negative_index(lazy_list):
    # Test accessing an item with a negative index
    assert lazy_list[-1] == 9
    assert lazy_list[-5] == 5
    with pytest.raises(IndexError):
        _ = lazy_list[-11]
