# file: codetiming/_timers.py:52-54
# asked: {"lines": [52, 54], "branches": []}
# gained: {"lines": [52, 54], "branches": []}

import pytest
from codetiming._timers import Timers

@pytest.fixture
def timers():
    """Fixture to create a Timers instance for testing."""
    return Timers()

def test_total_with_existing_timer(timers, monkeypatch):
    """Test total method with an existing timer."""
    timers._timings = {'test_timer': [1.0, 2.0, 3.0]}
    
    result = timers.total('test_timer')
    
    assert result == 6.0  # 1.0 + 2.0 + 3.0 = 6.0

def test_total_with_non_existing_timer(timers):
    """Test total method with a non-existing timer."""
    timers._timings = {}
    
    with pytest.raises(KeyError, match='non_existing_timer'):
        timers.total('non_existing_timer')
