# file: pymonet/maybe.py:44-58
# asked: {"lines": [44, 54, 55, 56, 57], "branches": [[54, 55], [54, 56]]}
# gained: {"lines": [44, 54, 55, 56, 57], "branches": [[54, 55], [54, 56]]}

import pytest
from pymonet.maybe import Maybe

def test_map_nothing():
    maybe_nothing = Maybe.nothing()
    result = maybe_nothing.map(lambda x: x + 1)
    assert result.is_nothing
    assert isinstance(result, Maybe)

def test_map_just():
    maybe_just = Maybe.just(5)
    result = maybe_just.map(lambda x: x + 1)
    assert not result.is_nothing
    assert result.value == 6
    assert isinstance(result, Maybe)

def test_map_with_none_return():
    maybe_just = Maybe.just(5)
    result = maybe_just.map(lambda x: None)
    assert not result.is_nothing
    assert result.value is None
    assert isinstance(result, Maybe)
