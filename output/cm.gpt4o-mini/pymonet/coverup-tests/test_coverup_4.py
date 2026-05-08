# file: pymonet/maybe.py:60-71
# asked: {"lines": [60, 69, 70, 71], "branches": [[69, 70], [69, 71]]}
# gained: {"lines": [60, 69, 70, 71], "branches": [[69, 70], [69, 71]]}

import pytest
from pymonet.maybe import Maybe

@pytest.fixture
def nothing_maybe():
    return Maybe.nothing()

@pytest.fixture
def just_maybe():
    return Maybe.just(5)

def test_bind_nothing(nothing_maybe):
    result = nothing_maybe.bind(lambda x: Maybe.just(x + 1))
    assert result.is_nothing
    assert result == Maybe.nothing()

def test_bind_just(just_maybe):
    result = just_maybe.bind(lambda x: Maybe.just(x + 1))
    assert not result.is_nothing
    assert result.value == 6

def test_bind_with_none_return(just_maybe):
    result = just_maybe.bind(lambda x: Maybe.nothing())
    assert result.is_nothing
    assert result == Maybe.nothing()
