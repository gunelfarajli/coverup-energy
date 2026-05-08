# file: pysnooper/utils.py:23-32
# asked: {"lines": [23, 24, 25, 26, 28, 29, 30, 31, 32], "branches": [[30, 31], [30, 32]]}
# gained: {"lines": [23, 24, 25, 28, 29, 30, 31], "branches": [[30, 31]]}

import pytest
import abc
from pysnooper.pycompat import ABC
from pysnooper.utils import WritableStream, _check_methods

class TestWritableStream:
    
    def test_writable_stream_subclasshook_direct(self):
        class TestClass:
            def write(self, s):
                pass
        
        assert WritableStream.__subclasshook__(TestClass) is True

    def test_writable_stream_subclasshook_no_write(self):
        class TestClass:
            pass
        
        assert WritableStream.__subclasshook__(TestClass) is NotImplemented

    def test_writable_stream_subclasshook_none_write(self):
        class TestClass:
            write = None
        
        assert WritableStream.__subclasshook__(TestClass) is NotImplemented

    def test_writable_stream_subclasshook_not_writable_stream(self):
        class TestClass:
            def write(self, s):
                pass
        
        class NotWritableStream(WritableStream):
            @classmethod
            def __subclasshook__(cls, C):
                return False
        
        assert NotWritableStream.__subclasshook__(TestClass) is False
