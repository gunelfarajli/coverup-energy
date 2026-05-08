# file: flutes/iterator.py:69-89
# asked: {"lines": [69, 81, 82, 83, 84, 85, 86, 87, 88, 89], "branches": [[81, 82], [81, 83], [85, 86], [85, 87]]}
# gained: {"lines": [69, 81, 82, 83, 84, 85, 86, 87, 88, 89], "branches": [[81, 82], [81, 83], [85, 86], [85, 87]]}

import pytest
from flutes.iterator import drop

def test_drop_negative_n():
    with pytest.raises(ValueError, match="`n` should be non-negative"):
        list(drop(-1, range(10)))

def test_drop_more_than_length():
    result = list(drop(15, range(10)))
    assert result == []

def test_drop_exact_length():
    result = list(drop(10, range(10)))
    assert result == []

def test_drop_some_elements():
    result = list(drop(5, range(10)))
    assert result == [5, 6, 7, 8, 9]

def test_drop_empty_iterable():
    result = list(drop(5, []))
    assert result == []
