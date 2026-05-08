# file: pysnooper/tracer.py:333-337
# asked: {"lines": [333, 334, 335, 336, 337], "branches": []}
# gained: {"lines": [333, 334, 335, 336, 337], "branches": []}

import pytest
from pysnooper.tracer import Tracer

@pytest.fixture
def tracer():
    return Tracer()

def test_set_thread_info_padding_increases_padding(tracer):
    # Initial padding
    tracer.thread_info_padding = 5
    thread_info = "info"
    
    # Call the method
    result = tracer.set_thread_info_padding(thread_info)
    
    # Assertions
    assert result == "info" + " " * (tracer.thread_info_padding - len(thread_info))  # Padded to the new length
    assert tracer.thread_info_padding == 5  # Padding should remain the same

def test_set_thread_info_padding_updates_padding(tracer):
    # Initial padding
    tracer.thread_info_padding = 5
    thread_info = "longer_info"
    
    # Call the method
    result = tracer.set_thread_info_padding(thread_info)
    
    # Assertions
    assert result == "longer_info"  # No padding needed
    assert tracer.thread_info_padding == len(thread_info)  # Padding should update to new length
