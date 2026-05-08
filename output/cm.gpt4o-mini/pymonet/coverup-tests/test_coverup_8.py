# file: pymonet/maybe.py:14-17
# asked: {"lines": [14, 15, 16, 17], "branches": [[16, 0], [16, 17]]}
# gained: {"lines": [14, 15, 16, 17], "branches": [[16, 0], [16, 17]]}

import pytest
from pymonet.maybe import Maybe  # Adjust the import according to your project structure

class TestMaybe:
    def test_init_with_value(self):
        maybe_instance = Maybe(42, False)
        assert maybe_instance.is_nothing is False
        assert maybe_instance.value == 42

    def test_init_with_nothing(self):
        maybe_instance = Maybe(None, True)
        assert maybe_instance.is_nothing is True
        with pytest.raises(AttributeError):
            _ = maybe_instance.value  # Should not have a value attribute
