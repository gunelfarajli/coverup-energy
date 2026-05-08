# file: pysnooper/pycompat.py:90-97
# asked: {"lines": [90, 91, 92, 93, 95, 96, 97], "branches": []}
# gained: {"lines": [90, 91, 92, 93, 95, 96, 97], "branches": []}

import pytest
import datetime as datetime_module
from pysnooper.pycompat import timedelta_parse

def test_timedelta_parse_valid_input():
    result = timedelta_parse("1:30:45.123456")
    expected = datetime_module.timedelta(hours=1, minutes=30, seconds=45, microseconds=123456)
    assert result == expected

def test_timedelta_parse_zero_values():
    result = timedelta_parse("0:0:0.0")
    expected = datetime_module.timedelta(hours=0, minutes=0, seconds=0, microseconds=0)
    assert result == expected

def test_timedelta_parse_large_values():
    result = timedelta_parse("100:59:59.999999")
    expected = datetime_module.timedelta(hours=100, minutes=59, seconds=59, microseconds=999999)
    assert result == expected

def test_timedelta_parse_invalid_format():
    with pytest.raises(ValueError):
        timedelta_parse("invalid_format")

def test_timedelta_parse_missing_values():
    with pytest.raises(ValueError):
        timedelta_parse("1:30")  # Missing seconds and microseconds
