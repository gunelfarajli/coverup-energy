# file: pysnooper/pycompat.py:86-88
# asked: {"lines": [86, 87, 88], "branches": []}
# gained: {"lines": [86, 87, 88], "branches": []}

import pytest
from pysnooper.pycompat import timedelta_format
import datetime as datetime_module

def test_timedelta_format_positive():
    # Test with a positive timedelta
    delta = datetime_module.timedelta(hours=1, minutes=30, seconds=15)
    result = timedelta_format(delta)
    expected_time = (datetime_module.datetime.min + delta).time().isoformat(timespec='microseconds')
    assert result == expected_time

def test_timedelta_format_negative():
    # Test with a negative timedelta that does not cause overflow
    delta = datetime_module.timedelta(hours=-1, minutes=30, seconds=15) + datetime_module.timedelta(days=1)
    result = timedelta_format(delta)
    expected_time = (datetime_module.datetime.min + delta).time().isoformat(timespec='microseconds')
    assert result == expected_time

def test_timedelta_format_zero():
    # Test with a zero timedelta
    delta = datetime_module.timedelta(0)
    result = timedelta_format(delta)
    expected_time = (datetime_module.datetime.min + delta).time().isoformat(timespec='microseconds')
    assert result == expected_time
