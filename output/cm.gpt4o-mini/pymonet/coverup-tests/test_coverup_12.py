# file: pymonet/maybe.py:24-33
# asked: {"lines": [24, 25, 33], "branches": []}
# gained: {"lines": [24, 25, 33], "branches": []}

import pytest
from pymonet.maybe import Maybe

class TestMaybe:
    def test_just_creates_non_empty_maybe(self):
        value = 42
        result = Maybe.just(value)
        assert isinstance(result, Maybe)
        assert result.value == value
        assert not result.is_nothing  # Corrected to use is_nothing instead of is_empty

    def test_just_creates_maybe_with_different_types(self):
        value = "test"
        result = Maybe.just(value)
        assert isinstance(result, Maybe)
        assert result.value == value
        assert not result.is_nothing  # Corrected to use is_nothing instead of is_empty

    def test_just_creates_maybe_with_none(self):
        value = None
        result = Maybe.just(value)
        assert isinstance(result, Maybe)
        assert result.value is None
        assert not result.is_nothing  # Corrected to use is_nothing instead of is_empty
