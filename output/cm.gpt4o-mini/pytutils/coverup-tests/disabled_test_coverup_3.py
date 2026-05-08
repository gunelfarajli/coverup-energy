# file: pytutils/env.py:44-67
# asked: {"lines": [55, 57, 59, 60, 62, 64, 65, 67], "branches": [[59, 60], [59, 67], [64, 59], [64, 65]]}
# gained: {"lines": [55, 57, 59, 60, 62, 64, 65, 67], "branches": [[59, 60], [59, 67], [64, 59], [64, 65]]}

import collections
import os
import pytest
from unittest.mock import patch
from pytutils.env import load_env_file

def test_load_env_file_with_existing_vars(monkeypatch):
    # Set up environment variables for testing
    monkeypatch.setenv('HOME', '/home/user')
    monkeypatch.setenv('PATH', '/usr/local/bin')

    lines = [
        'TEST=${HOME}/yeee-$PATH',
        'THISIS=~/a/test',
        'YOLO=~/swaggins/$NONEXISTENT_VAR_THAT_DOES_NOT_EXIST'
    ]
    
    expected = collections.OrderedDict([
        ('TEST', '/home/user/yeee-/usr/local/bin'),
        ('THISIS', '/home/user/a/test'),
        ('YOLO', '/home/user/swaggins/$NONEXISTENT_VAR_THAT_DOES_NOT_EXIST')
    ])
    
    result = load_env_file(lines, write_environ=os.environ)
    
    assert result == expected
    assert os.environ['TEST'] == expected['TEST']
    assert os.environ['THISIS'] == expected['THISIS']
    assert os.environ['YOLO'] == expected['YOLO']

def test_load_env_file_with_no_write_environ():
    lines = [
        'TEST=value1',
        'ANOTHER=value2'
    ]
    
    result = load_env_file(lines, write_environ=None)
    
    expected = collections.OrderedDict([
        ('TEST', 'value1'),
        ('ANOTHER', 'value2')
    ])
    
    assert result == expected
    assert 'TEST' not in os.environ
    assert 'ANOTHER' not in os.environ
