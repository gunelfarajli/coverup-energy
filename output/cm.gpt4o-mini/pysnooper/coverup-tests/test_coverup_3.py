# file: pysnooper/utils.py:23-32
# asked: {"lines": [23, 24, 25, 26, 28, 29, 30, 31, 32], "branches": [[30, 31], [30, 32]]}
# gained: {"lines": [23, 24, 25, 28, 29, 30, 31, 32], "branches": [[30, 31], [30, 32]]}

import pytest
from pysnooper.utils import WritableStream

class TestWritableStream(WritableStream):
    def write(self, s):
        return s

def test_subclasshook_with_valid_subclass():
    class ValidStream(TestWritableStream):
        def write(self, s):
            return s

    assert issubclass(ValidStream, WritableStream)

def test_subclasshook_with_invalid_subclass():
    class InvalidStream:
        pass

    assert not issubclass(InvalidStream, WritableStream)

def test_subclasshook_with_partial_implementation():
    class PartialStream(WritableStream):
        def write(self, s):
            pass

    assert issubclass(PartialStream, WritableStream)
