# file: pysnooper/tracer.py:257-287
# asked: {"lines": [273, 274, 278], "branches": []}
# gained: {"lines": [273, 274], "branches": []}

import pytest
import functools
import inspect
from pysnooper import pycompat
from pysnooper.tracer import Tracer  # Adjusted import to correctly reference Tracer

@pytest.fixture
def tracer():
    return Tracer()

def test_simple_wrapper(tracer):
    @tracer._wrap_function
    def sample_function(x):
        return x + 1

    result = sample_function(1)
    assert result == 2

def test_generator_wrapper(tracer):
    @tracer._wrap_function
    def sample_generator():
        yield 1
        yield 2

    gen = sample_generator()
    result1 = next(gen)
    result2 = next(gen)
    assert result1 == 1
    assert result2 == 2

def test_generator_wrapper_stop_iteration(tracer):
    @tracer._wrap_function
    def sample_generator():
        yield 1
        yield 2

    gen = sample_generator()
    next(gen)  # Get the first value
    next(gen)  # Get the second value
    with pytest.raises(StopIteration):
        next(gen)  # This should raise StopIteration

def test_generator_wrapper_exception(tracer):
    @tracer._wrap_function
    def sample_generator():
        yield 1
        yield 2
        raise ValueError("An error occurred")

    gen = sample_generator()
    next(gen)  # Get the first value
    next(gen)  # Get the second value
    with pytest.raises(ValueError, match="An error occurred"):
        next(gen)  # This should raise ValueError
