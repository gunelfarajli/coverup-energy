# file: pymonet/maybe.py:127-138
# asked: {"lines": [127, 134, 136, 137, 138], "branches": [[136, 137], [136, 138]]}
# gained: {"lines": [127, 134, 136, 137, 138], "branches": [[136, 137], [136, 138]]}

import pytest
from pymonet.maybe import Maybe
from pymonet.box import Box

class TestMaybe:
    def test_to_box_with_nothing(self):
        # Arrange
        maybe_nothing = Maybe(None, True)

        # Act
        result = maybe_nothing.to_box()

        # Assert
        assert isinstance(result, Box)
        assert result.value is None

    def test_to_box_with_value(self):
        # Arrange
        maybe_value = Maybe('test_value', False)

        # Act
        result = maybe_value.to_box()

        # Assert
        assert isinstance(result, Box)
        assert result.value == 'test_value'
