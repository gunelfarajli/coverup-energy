# file: pysnooper/tracer.py:111-133
# asked: {"lines": [121, 123, 129, 131, 132], "branches": [[126, 129]]}
# gained: {"lines": [121, 123, 129, 131, 132], "branches": [[126, 129]]}

import pytest
import sys
from unittest import mock
from pysnooper import utils, pycompat
from pysnooper.tracer import get_write_function, FileWriter

def test_get_write_function_none_output_unicode_error(monkeypatch):
    # Mock sys.stderr to raise UnicodeEncodeError on first call and succeed on second call
    class MockStderr:
        def __init__(self):
            self.call_count = 0

        def write(self, s):
            if self.call_count == 0:
                self.call_count += 1
                raise UnicodeEncodeError("mock", "mock", 1, 1, "mock")
            else:
                self.written = s

    mock_stderr = MockStderr()
    monkeypatch.setattr(sys, 'stderr', mock_stderr)

    # Mock utils.shitcode to return a specific value
    monkeypatch.setattr(utils, 'shitcode', lambda s: 'encoded')

    write = get_write_function(None, False)
    write('test')
    assert mock_stderr.written == 'encoded'

def test_get_write_function_is_path(monkeypatch):
    # Mock FileWriter to check if it is called correctly
    mock_file_writer = mock.Mock()
    monkeypatch.setattr('pysnooper.tracer.FileWriter', mock_file_writer)

    get_write_function('path/to/file', True)
    mock_file_writer.assert_called_once_with('path/to/file', True)

def test_get_write_function_callable_output():
    mock_callable = mock.Mock()
    write = get_write_function(mock_callable, False)
    write('test')
    mock_callable.assert_called_once_with('test')

def test_get_write_function_writable_stream():
    class MockWritableStream:
        def write(self, s):
            self.written = s

    mock_stream = MockWritableStream()
    write = get_write_function(mock_stream, False)
    write('test')
    assert mock_stream.written == 'test'
