# file: pymonet/maybe.py:114-125
# asked: {"lines": [114, 121, 123, 124, 125], "branches": [[123, 124], [123, 125]]}
# gained: {"lines": [114, 121, 123, 124, 125], "branches": [[123, 124], [123, 125]]}

import pytest
from pymonet.maybe import Maybe
from pymonet.either import Left, Right

@pytest.fixture
def maybe_with_value():
    return Maybe(value=42, is_nothing=False)

@pytest.fixture
def maybe_nothing():
    return Maybe(value=None, is_nothing=True)

def test_to_either_with_value(maybe_with_value):
    result = maybe_with_value.to_either()
    assert isinstance(result, Right)
    assert result.value == 42

def test_to_either_with_nothing(maybe_nothing):
    result = maybe_nothing.to_either()
    assert isinstance(result, Left)
    assert result.value is None
