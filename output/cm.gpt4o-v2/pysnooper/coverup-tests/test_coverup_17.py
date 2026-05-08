# file: pysnooper/tracer.py:246-255
# asked: {"lines": [246, 247, 250, 251, 253, 254, 255], "branches": [[247, 250], [247, 255], [250, 251], [250, 253], [253, 247], [253, 254]]}
# gained: {"lines": [246, 247, 250, 251, 253, 254, 255], "branches": [[247, 250], [247, 255], [250, 251], [250, 253], [253, 247], [253, 254]]}

import pytest
import inspect
from pysnooper import pycompat
from pysnooper.tracer import Tracer

class DummyClass:
    def regular_method(self):
        return "regular"

    async def coroutine_method(self):
        return "coroutine"

    def generator_method(self):
        yield "generator"

@pytest.fixture
def tracer():
    return Tracer()

def test_wrap_class_regular_method(tracer, mocker):
    mocker.patch.object(tracer, '_wrap_function', side_effect=lambda x: x)
    wrapped_class = tracer._wrap_class(DummyClass)
    instance = wrapped_class()
    assert instance.regular_method() == "regular"

def test_wrap_class_coroutine_method(tracer, mocker):
    mocker.patch.object(tracer, '_wrap_function', side_effect=lambda x: x)
    wrapped_class = tracer._wrap_class(DummyClass)
    assert inspect.iscoroutinefunction(wrapped_class.coroutine_method)

def test_wrap_class_generator_method(tracer, mocker):
    mocker.patch.object(tracer, '_wrap_function', side_effect=lambda x: x)
    wrapped_class = tracer._wrap_class(DummyClass)
    assert inspect.isgeneratorfunction(wrapped_class.generator_method)
