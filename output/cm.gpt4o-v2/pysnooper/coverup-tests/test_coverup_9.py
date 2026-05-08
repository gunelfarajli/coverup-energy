# file: pysnooper/tracer.py:257-287
# asked: {"lines": [257, 258, 260, 261, 262, 263, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 280, 281, 282, 283, 284, 285, 287], "branches": [[269, 270], [280, 281], [280, 282], [282, 283], [282, 284], [284, 285], [284, 287]]}
# gained: {"lines": [257, 258, 260, 261, 262, 263, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 280, 281, 282, 283, 284, 285, 287], "branches": [[269, 270], [280, 281], [280, 282], [282, 283], [282, 284], [284, 285], [284, 287]]}

import pytest
from unittest.mock import MagicMock, patch
from pysnooper.tracer import Tracer
import inspect

@pytest.fixture
def tracer():
    return Tracer()

def test_wrap_function_simple(tracer):
    def simple_function():
        return "simple"

    wrapped_function = tracer._wrap_function(simple_function)
    assert wrapped_function() == "simple"

def test_wrap_function_generator(tracer):
    def generator_function():
        yield "gen"
    
    wrapped_function = tracer._wrap_function(generator_function)
    gen = wrapped_function()
    assert next(gen) == "gen"
    with pytest.raises(StopIteration):
        next(gen)

def test_wrap_function_coroutine(tracer):
    with patch('pysnooper.pycompat.iscoroutinefunction', return_value=True):
        def coroutine_function():
            pass

        with pytest.raises(NotImplementedError):
            tracer._wrap_function(coroutine_function)

def test_wrap_function_asyncgen(tracer):
    with patch('pysnooper.pycompat.isasyncgenfunction', return_value=True):
        def asyncgen_function():
            yield

        with pytest.raises(NotImplementedError):
            tracer._wrap_function(asyncgen_function)
