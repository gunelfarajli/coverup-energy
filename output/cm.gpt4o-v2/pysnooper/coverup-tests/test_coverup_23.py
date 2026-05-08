# file: pysnooper/tracer.py:237-244
# asked: {"lines": [238, 239, 241, 242, 244], "branches": [[238, 239], [238, 241], [241, 242], [241, 244]]}
# gained: {"lines": [238, 239, 241, 242, 244], "branches": [[238, 239], [238, 241], [241, 242], [241, 244]]}

import pytest
import inspect
from unittest import mock
from pysnooper.tracer import Tracer, DISABLED

@pytest.fixture
def tracer():
    return Tracer()

def test_tracer_call_with_disabled(monkeypatch, tracer):
    monkeypatch.setattr('pysnooper.tracer.DISABLED', True)
    def dummy_function():
        pass
    result = tracer(dummy_function)
    assert result is dummy_function

def test_tracer_call_with_class(tracer):
    class DummyClass:
        def method(self):
            pass
    with mock.patch.object(tracer, '_wrap_class', wraps=tracer._wrap_class) as mock_wrap_class:
        result = tracer(DummyClass)
        mock_wrap_class.assert_called_once_with(DummyClass)
        assert result is DummyClass

def test_tracer_call_with_function(tracer):
    def dummy_function():
        pass
    with mock.patch.object(tracer, '_wrap_function', wraps=tracer._wrap_function) as mock_wrap_function:
        result = tracer(dummy_function)
        mock_wrap_function.assert_called_once_with(dummy_function)
        assert result is not dummy_function
        assert callable(result)
