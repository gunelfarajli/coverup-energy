# file: pytutils/env.py:7-10
# asked: {"lines": [7, 8, 9, 10], "branches": []}
# gained: {"lines": [7, 8, 9, 10], "branches": []}

import os
import pytest

from pytutils.env import expand

def test_expand_with_environment_variable(monkeypatch):
    # Set an environment variable
    monkeypatch.setenv('TEST_VAR', 'value')
    result = expand('$TEST_VAR')
    assert result == 'value'

def test_expand_with_home_directory(monkeypatch):
    # Mock the home directory
    monkeypatch.setattr(os.path, 'expanduser', lambda x: '/mock/home' if x == '~' else x)
    result = expand('~')
    assert result == '/mock/home'
