# file: pymonet/maybe.py:166-177
# asked: {"lines": [166, 173, 175, 176, 177], "branches": [[175, 176], [175, 177]]}
# gained: {"lines": [166, 173, 175, 176, 177], "branches": [[175, 176], [175, 177]]}

import pytest
from pymonet.maybe import Maybe
from pymonet.validation import Validation

class TestMaybe:
    @pytest.fixture
    def nothing_maybe(self):
        """Fixture for a Maybe instance that is 'nothing'."""
        return Maybe(value=None, is_nothing=True)

    @pytest.fixture
    def just_maybe(self):
        """Fixture for a Maybe instance that has a value."""
        return Maybe(value='some_value', is_nothing=False)

    def test_to_validation_nothing(self, nothing_maybe):
        """Test to_validation on a Maybe that is 'nothing'."""
        result = nothing_maybe.to_validation()
        assert isinstance(result, Validation)
        assert result.value is None
        assert result.errors == []

    def test_to_validation_just(self, just_maybe):
        """Test to_validation on a Maybe that has a value."""
        result = just_maybe.to_validation()
        assert isinstance(result, Validation)
        assert result.value == 'some_value'
        assert result.errors == []
