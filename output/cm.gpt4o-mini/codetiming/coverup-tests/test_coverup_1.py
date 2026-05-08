# file: codetiming/_timers.py:30-33
# asked: {"lines": [30, 32, 33], "branches": []}
# gained: {"lines": [30, 32, 33], "branches": []}

import pytest
from codetiming._timers import Timers

@pytest.fixture
def timers():
    """Fixture to create a Timers instance."""
    return Timers()

def test_clear_timers(timers):
    """Test the clear method of Timers."""
    timers.data['timer1'] = 1.0
    timers.data['timer2'] = 2.0
    timers._timings['timer1'] = 1.0
    timers._timings['timer2'] = 2.0

    # Ensure timers are set before clearing
    assert len(timers.data) == 2
    assert len(timers._timings) == 2

    # Clear the timers
    timers.clear()

    # Verify that the timers have been cleared
    assert len(timers.data) == 0
    assert len(timers._timings) == 0
