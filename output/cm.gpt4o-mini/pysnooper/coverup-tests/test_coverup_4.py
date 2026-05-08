# file: pysnooper/tracer.py:41-43
# asked: {"lines": [41, 42, 43], "branches": []}
# gained: {"lines": [41, 42, 43], "branches": []}

import pytest
from pysnooper.tracer import UnavailableSource

def test_unavailable_source_getitem():
    source = UnavailableSource()
    result = source[0]  # Accessing the first item
    assert result == 'SOURCE IS UNAVAILABLE'

def test_unavailable_source_getitem_negative_index():
    source = UnavailableSource()
    result = source[-1]  # Accessing with a negative index
    assert result == 'SOURCE IS UNAVAILABLE'
