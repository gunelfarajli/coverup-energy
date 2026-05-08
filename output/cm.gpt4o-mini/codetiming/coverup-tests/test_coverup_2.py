# file: codetiming/_timers.py:56-58
# asked: {"lines": [56, 58], "branches": []}
# gained: {"lines": [56, 58], "branches": []}

import pytest
from codetiming._timers import Timers

@pytest.fixture
def timers():
    return Timers()

def test_min_with_existing_timer(timers, monkeypatch):
    timers._timings = {
        'test_timer': [1.0, 2.0, 3.0]
    }
    result = timers.min('test_timer')
    assert result == 1.0

def test_min_with_empty_timer(timers, monkeypatch):
    timers._timings = {
        'test_timer': []
    }
    result = timers.min('test_timer')
    assert result == 0.0

def test_min_with_non_existing_timer(timers):
    with pytest.raises(KeyError):
        timers.min('non_existing_timer')
