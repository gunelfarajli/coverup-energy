# file: pysnooper/utils.py:23-32
# asked: {"lines": [26, 32], "branches": [[30, 32]]}
# gained: {"lines": [32], "branches": [[30, 32]]}

import pytest
from pysnooper.utils import WritableStream
from unittest.mock import MagicMock

def test_writable_stream_subclasshook():
    class TestStream:
        def write(self, s):
            pass

    class TestStreamInvalid:
        pass

    assert WritableStream.__subclasshook__(TestStream) is True
    assert WritableStream.__subclasshook__(TestStreamInvalid) is NotImplemented

def test_writable_stream_write():
    with pytest.raises(TypeError):
        instance = WritableStream()
        instance.write("test")

def test_writable_stream_abstract_method():
    class TestStream(WritableStream):
        def write(self, s):
            pass

    instance = TestStream()
    instance.write("test")

def test_writable_stream_subclasshook_not_writablestream():
    class TestStream:
        def write(self, s):
            pass

    class NotWritableStream(WritableStream):
        @classmethod
        def __subclasshook__(cls, C):
            return super().__subclasshook__(C)

    assert NotWritableStream.__subclasshook__(TestStream) is NotImplemented
