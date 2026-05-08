# file: pymonet/maybe.py:101-112
# asked: {"lines": [101, 110, 111, 112], "branches": [[110, 111], [110, 112]]}
# gained: {"lines": [101, 110, 111, 112], "branches": [[110, 111], [110, 112]]}

import pytest
from pymonet.maybe import Maybe

def test_get_or_else_with_nothing():
    maybe_nothing = Maybe.nothing()
    default_value = "default"
    result = maybe_nothing.get_or_else(default_value)
    assert result == default_value

def test_get_or_else_with_value():
    maybe_value = Maybe.just("value")
    default_value = "default"
    result = maybe_value.get_or_else(default_value)
    assert result == "value"
