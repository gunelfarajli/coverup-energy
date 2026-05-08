# file: pymonet/maybe.py:153-164
# asked: {"lines": [153, 160, 162, 163, 164], "branches": [[162, 163], [162, 164]]}
# gained: {"lines": [153, 160, 162, 163, 164], "branches": [[162, 163], [162, 164]]}

import pytest
from pymonet.maybe import Maybe
from pymonet.monad_try import Try

class TestMaybe:
    def test_to_try_with_nothing(self):
        # Arrange
        maybe_nothing = Maybe(None, True)

        # Act
        result = maybe_nothing.to_try()

        # Assert
        assert isinstance(result, Try)
        assert result.value is None
        assert not result.is_success

    def test_to_try_with_just_value(self):
        # Arrange
        maybe_just = Maybe('some_value', False)

        # Act
        result = maybe_just.to_try()

        # Assert
        assert isinstance(result, Try)
        assert result.value == 'some_value'
        assert result.is_success
