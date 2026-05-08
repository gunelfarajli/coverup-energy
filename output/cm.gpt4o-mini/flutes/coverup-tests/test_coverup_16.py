# file: flutes/iterator.py:333-338
# asked: {"lines": [333, 334, 335, 336, 337, 338], "branches": [[334, 335], [334, 336]]}
# gained: {"lines": [333, 334, 335, 336, 337, 338], "branches": [[334, 335], [334, 336]]}

import pytest

class TestRange:
    @pytest.fixture
    def range_instance(self):
        # Create a Range instance with initial values
        from flutes.iterator import Range
        instance = Range(10)  # Initialize with a stop value
        instance.val = 0
        instance.step = 1
        return instance

    def test_next_within_bounds(self, range_instance):
        # Test the __next__ method when within bounds
        result = next(range_instance)
        assert result == 0
        assert range_instance.val == 1

    def test_next_at_bounds(self, range_instance):
        # Advance to the last value
        for _ in range(10):
            next(range_instance)
        # Test that StopIteration is raised when at bounds
        with pytest.raises(StopIteration):
            next(range_instance)

    def test_next_exceeding_bounds(self, range_instance):
        # Advance beyond the bounds
        for _ in range(10):
            next(range_instance)
        # Ensure that the value does not change after StopIteration
        with pytest.raises(StopIteration):
            next(range_instance)
        assert range_instance.val == 10
