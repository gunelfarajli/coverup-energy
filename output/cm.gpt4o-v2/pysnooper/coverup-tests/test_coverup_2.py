# file: pysnooper/pycompat.py:86-88
# asked: {"lines": [86, 87, 88], "branches": []}
# gained: {"lines": [86, 87, 88], "branches": []}

import pytest
import datetime as datetime_module
from pysnooper.pycompat import timedelta_format

def test_timedelta_format():
    # Create a timedelta of 1 day, 2 hours, 3 minutes, 4 seconds, and 5 microseconds
    td = datetime_module.timedelta(days=1, hours=2, minutes=3, seconds=4, microseconds=5)
    
    # Call the function
    result = timedelta_format(td)
    
    # Verify the result
    expected_time = (datetime_module.datetime.min + td).time().isoformat(timespec='microseconds')
    assert result == expected_time

