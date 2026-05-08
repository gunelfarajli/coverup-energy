# file: flutes/iterator.py:237-251
# asked: {"lines": [237, 238, 239, 240, 242, 243, 245, 246, 247, 248, 249, 250, 251], "branches": []}
# gained: {"lines": [237, 238, 239, 240, 242, 243, 245, 246, 247, 248, 249, 250, 251], "branches": []}

import pytest
from flutes.iterator import LazyList

@pytest.fixture
def lazy_list():
    return LazyList(range(5))

def test_lazy_list_iterator_next(lazy_list):
    iterator = lazy_list.LazyListIterator(lazy_list)
    results = [next(iterator) for _ in range(5)]
    assert results == [0, 1, 2, 3, 4]

def test_lazy_list_iterator_stop_iteration(lazy_list):
    iterator = lazy_list.LazyListIterator(lazy_list)
    for _ in range(5):
        next(iterator)
    with pytest.raises(StopIteration):
        next(iterator)

def test_lazy_list_iterator_iter(lazy_list):
    iterator = lazy_list.LazyListIterator(lazy_list)
    assert list(iterator) == [0, 1, 2, 3, 4]
