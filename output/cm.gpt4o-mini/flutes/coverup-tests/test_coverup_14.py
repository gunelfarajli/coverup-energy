# file: flutes/iterator.py:168-197
# asked: {"lines": [168, 187, 188, 189, 190, 191, 193, 194, 195, 196, 197], "branches": [[188, 189], [188, 190], [190, 191], [190, 193], [195, 0], [195, 196]]}
# gained: {"lines": [168, 187, 188, 189, 190, 191, 193, 194, 195, 196, 197], "branches": [[188, 189], [188, 190], [190, 191], [190, 193], [195, 0], [195, 196]]}

import pytest
from flutes.iterator import scanl

def test_scanl_with_initial_value():
    result = list(scanl(lambda acc, x: acc + x, [1, 2, 3, 4], 0))
    assert result == [0, 1, 3, 6, 10]

def test_scanl_without_initial_value():
    result = list(scanl(lambda acc, x: acc + x, [1, 2, 3, 4]))
    assert result == [1, 3, 6, 10]

def test_scanl_with_string_concatenation():
    result = list(scanl(lambda acc, x: acc + x, ['a', 'b', 'c', 'd']))
    assert result == ['a', 'ab', 'abc', 'abcd']

def test_scanl_with_too_many_arguments():
    with pytest.raises(ValueError, match="Too many arguments"):
        list(scanl(lambda acc, x: acc + x, [1, 2, 3], 0, 1))

def test_scanl_with_empty_iterable():
    result = list(scanl(lambda acc, x: acc + x, [], 0))
    assert result == [0]

def test_scanl_with_single_element_iterable():
    result = list(scanl(lambda acc, x: acc + x, [42]))
    assert result == [42]
