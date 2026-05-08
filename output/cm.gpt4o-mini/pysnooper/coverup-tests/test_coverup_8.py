# file: pysnooper/tracer.py:257-287
# asked: {"lines": [257, 258, 260, 261, 262, 263, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 280, 281, 282, 283, 284, 285, 287], "branches": [[269, 270], [280, 281], [280, 282], [282, 283], [282, 284], [284, 285], [284, 287]]}
# gained: {"lines": [257, 258, 260, 261, 262, 263, 265, 266, 267, 268, 269, 270, 271, 272, 275, 276, 277, 280, 281, 282, 283, 284, 285, 287], "branches": [[269, 270], [280, 281], [280, 282], [282, 283], [282, 284], [284, 285], [284, 287]]}

import pytest
import inspect
from pysnooper.tracer import Tracer  # Adjusted import to point to the correct module
from pysnooper import pycompat

@pytest.fixture
def tracer():
    return Tracer()

def test_wrap_simple_function(tracer):
    def simple_function(x):
        return x + 1

    wrapped_function = tracer._wrap_function(simple_function)
    result = wrapped_function(1)
    assert result == 2

def test_wrap_generator_function(tracer):
    def generator_function():
        yield 1
        yield 2

    wrapped_function = tracer._wrap_function(generator_function)
    gen = wrapped_function()
    assert next(gen) == 1
    assert next(gen) == 2

def test_wrap_coroutine_function(tracer):
    async def coroutine_function():
        return 42

    with pytest.raises(NotImplementedError):
        tracer._wrap_function(coroutine_function)

def test_wrap_asyncgen_function(tracer):
    async def asyncgen_function():
        yield 42

    with pytest.raises(NotImplementedError):
        tracer._wrap_function(asyncgen_function)
