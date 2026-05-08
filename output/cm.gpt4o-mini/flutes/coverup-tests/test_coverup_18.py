# file: flutes/iterator.py:258-261
# asked: {"lines": [259, 260, 261], "branches": [[259, 260], [259, 261]]}
# gained: {"lines": [259, 260, 261], "branches": [[259, 260], [259, 261]]}

import pytest
from flutes.iterator import LazyList

def test_lazylist_iter_exhausted():
    lazy_list = LazyList(range(5))
    lazy_list._fetch_until(None)  # Fetch all items to populate the list
    lazy_list.exhausted = True  # Set exhausted to True to test this branch
    result = list(iter(lazy_list))
    assert result == [0, 1, 2, 3, 4]  # Ensure the list is returned correctly

def test_lazylist_iter_not_exhausted():
    lazy_list = LazyList(range(5))
    result = iter(lazy_list)  # Should return an iterator
    assert isinstance(result, LazyList.LazyListIterator)  # Ensure it's the correct iterator type
    assert next(result) == 0  # Check the first item is correct
    assert next(result) == 1  # Check the second item is correct
