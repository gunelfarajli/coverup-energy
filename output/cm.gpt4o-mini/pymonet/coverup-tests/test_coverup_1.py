# file: pymonet/maybe.py:87-99
# asked: {"lines": [87, 97, 98, 99], "branches": [[97, 98], [97, 99]]}
# gained: {"lines": [87, 97, 98, 99], "branches": [[97, 98], [97, 99]]}

import pytest
from pymonet.maybe import Maybe

def test_filter_nothing():
    maybe_nothing = Maybe.nothing()
    result = maybe_nothing.filter(lambda x: x > 0)
    assert result.is_nothing

def test_filter_false_condition():
    maybe_value = Maybe.just(5)
    result = maybe_value.filter(lambda x: x < 0)
    assert result.is_nothing

def test_filter_true_condition():
    maybe_value = Maybe.just(5)
    result = maybe_value.filter(lambda x: x > 0)
    assert not result.is_nothing
    assert result.value == 5
