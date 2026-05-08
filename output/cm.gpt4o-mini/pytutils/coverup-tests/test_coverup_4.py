# file: pytutils/env.py:44-67
# asked: {"lines": [55, 57, 59, 60, 62, 64, 65, 67], "branches": [[59, 60], [59, 67], [64, 59], [64, 65]]}
# gained: {"lines": [55, 57, 59, 60, 62, 64, 65, 67], "branches": [[59, 60], [59, 67], [64, 59], [64, 65]]}

import collections
import os
import pytest
from unittest.mock import patch
from pytutils.env import load_env_file

def test_load_env_file_with_expansion(monkeypatch):
    # Prepare the input lines for the env file
    lines = [
        'TEST=${HOME}/yeee-$PATH',
        'THISIS=~/a/test',
        'YOLO=~/swaggins/$NONEXISTENT_VAR_THAT_DOES_NOT_EXIST'
    ]
    
    # Mock the environment variables
    monkeypatch.setenv('HOME', '/home/user')
    monkeypatch.setenv('PATH', '/usr/bin')
    
    # Call the function
    result = load_env_file(lines, write_environ={})
    
    # Expected results after expansion
    expected = collections.OrderedDict([
        ('TEST', '/home/user/yeee-/usr/bin'),
        ('THISIS', '/home/user/a/test'),
        ('YOLO', '/home/user/swaggins/$NONEXISTENT_VAR_THAT_DOES_NOT_EXIST')
    ])
    
    # Assertions to verify the results
    assert result == expected
    # Check the write_environ dictionary instead of os.environ
    assert result['TEST'] == '/home/user/yeee-/usr/bin'
    assert result['THISIS'] == '/home/user/a/test'
    assert result['YOLO'] == '/home/user/swaggins/$NONEXISTENT_VAR_THAT_DOES_NOT_EXIST'

def test_load_env_file_with_none_write_environ():
    lines = ['TEST=value']
    
    # Call the function with None as write_environ
    result = load_env_file(lines, write_environ=None)
    
    # Expected result
    expected = collections.OrderedDict([('TEST', 'value')])
    
    # Assertions to verify the results
    assert result == expected
