# file: pysnooper/tracer.py:136-145
# asked: {"lines": [138, 139, 142, 143, 144, 145], "branches": []}
# gained: {"lines": [138, 139, 142, 143, 144, 145], "branches": []}

import pytest
from unittest.mock import mock_open, patch
from pysnooper.tracer import FileWriter

def test_file_writer_overwrite():
    mock_path = 'test_file.txt'
    writer = FileWriter(mock_path, overwrite=True)
    
    with patch('builtins.open', mock_open()) as mocked_file:
        writer.write('Hello, World!')
        mocked_file.assert_called_once_with(mock_path, 'w', encoding='utf-8')
        mocked_file().write.assert_called_once_with('Hello, World!')
    
    assert writer.overwrite is False

def test_file_writer_append():
    mock_path = 'test_file.txt'
    writer = FileWriter(mock_path, overwrite=False)
    
    with patch('builtins.open', mock_open()) as mocked_file:
        writer.write('Hello, World!')
        mocked_file.assert_called_once_with(mock_path, 'a', encoding='utf-8')
        mocked_file().write.assert_called_once_with('Hello, World!')
    
    assert writer.overwrite is False
