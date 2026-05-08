# file: flutes/iterator.py:253-256
# asked: {"lines": [253, 254, 255, 256], "branches": []}
# gained: {"lines": [253, 254, 255, 256], "branches": []}

import pytest

from flutes.iterator import LazyList

def test_lazylist_initialization_with_empty_iterable():
    lazy_list = LazyList([])
    assert lazy_list.list == []
    assert lazy_list.exhausted is False

def test_lazylist_initialization_with_non_empty_iterable():
    lazy_list = LazyList([1, 2, 3])
    assert lazy_list.list == []
    assert lazy_list.exhausted is False

def test_lazylist_initialization_with_string_iterable():
    lazy_list = LazyList("abc")
    assert lazy_list.list == []
    assert lazy_list.exhausted is False
