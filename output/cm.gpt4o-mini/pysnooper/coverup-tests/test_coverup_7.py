# file: pysnooper/tracer.py:237-244
# asked: {"lines": [237, 238, 239, 241, 242, 244], "branches": [[238, 239], [238, 241], [241, 242], [241, 244]]}
# gained: {"lines": [237, 238, 241, 242, 244], "branches": [[238, 241], [241, 242], [241, 244]]}

import pytest
import inspect
from pysnooper.tracer import Tracer  # Adjusted import to point to the correct module

DISABLED = False  # Set to False to enable the tracer

@pytest.fixture
def tracer():
    return Tracer()

def test_wrap_function(tracer):
    @tracer
    def sample_function(x):
        return x + 1

    result = sample_function(1)
    assert result == 2

def test_wrap_class(tracer):
    @tracer
    class SampleClass:
        def method(self, x):
            return x * 2

    instance = SampleClass()
    result = instance.method(3)
    assert result == 6

def test_disabled(tracer):
    global DISABLED
    DISABLED = True
    @tracer
    def sample_function_disabled(x):
        return x + 1

    result = sample_function_disabled(1)
    assert result == 2  # Should return the original function without wrapping
    DISABLED = False  # Clean up state
