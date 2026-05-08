# file: cookiecutter/prompt.py:35-41
# asked: {"lines": [35, 41], "branches": []}
# gained: {"lines": [35, 41], "branches": []}

import pytest
from unittest.mock import patch
from cookiecutter.prompt import read_repo_password

def test_read_repo_password(monkeypatch):
    # Simulate user input for the password prompt
    monkeypatch.setattr('click.prompt', lambda question, hide_input: 'test_password')
    
    result = read_repo_password("Enter your password:")
    
    assert result == 'test_password'
