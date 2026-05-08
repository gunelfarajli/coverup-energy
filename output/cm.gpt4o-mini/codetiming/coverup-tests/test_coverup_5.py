# file: codetiming/_timers.py:68-70
# asked: {"lines": [68, 70], "branches": []}
# gained: {"lines": [68, 70], "branches": []}

import pytest
from unittest.mock import MagicMock
from codetiming._timers import Timers

@pytest.fixture
def timers():
    return Timers()

def test_median_with_no_values(timers):
    # Mock the _timings attribute to simulate no values for the timer
    timers._timings = {"test_timer": []}
    timers.apply = MagicMock(side_effect=lambda func, name: func(timers._timings[name]))
    
    result = timers.median("test_timer")
    
    # Assert that the median of an empty list returns 0
    assert result == 0
    timers.apply.assert_called_once()

def test_median_with_values(timers):
    # Mock the _timings attribute to simulate values for the timer
    timers._timings = {"test_timer": [1, 2, 3, 4, 5]}
    timers.apply = MagicMock(side_effect=lambda func, name: func(timers._timings[name]))
    
    result = timers.median("test_timer")
    
    # Assert that the median of the list [1, 2, 3, 4, 5] is 3
    assert result == 3
    timers.apply.assert_called_once()
