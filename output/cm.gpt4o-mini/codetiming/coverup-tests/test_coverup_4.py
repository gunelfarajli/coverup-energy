# file: codetiming/_timers.py:60-62
# asked: {"lines": [60, 62], "branches": []}
# gained: {"lines": [60, 62], "branches": []}

import pytest
from codetiming._timers import Timers

@pytest.fixture
def timers():
    return Timers()

def test_max_with_existing_timer(timers, monkeypatch):
    # Setup: Add a timer with some values
    timers._timings = {'test_timer': [1.0, 2.0, 3.0]}
    
    # Execute: Call the max method
    result = timers.max('test_timer')
    
    # Assert: Check that the max value is correct
    assert result == 3.0

def test_max_with_empty_timer(timers, monkeypatch):
    # Setup: Add a timer with an empty list
    timers._timings = {'test_timer': []}
    
    # Execute: Call the max method
    result = timers.max('test_timer')
    
    # Assert: Check that the max value is 0 for empty list
    assert result == 0.0

def test_max_with_non_existing_timer(timers):
    # Execute & Assert: Check that KeyError is raised for non-existing timer
    with pytest.raises(KeyError):
        timers.max('non_existing_timer')
