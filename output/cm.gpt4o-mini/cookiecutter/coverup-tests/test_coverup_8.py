# file: cookiecutter/prompt.py:44-78
# asked: {"lines": [54, 55, 57, 58, 60, 61, 63, 64, 66, 67, 68, 69, 70, 71, 75, 76, 78], "branches": [[54, 55], [54, 57], [57, 58], [57, 60]]}
# gained: {"lines": [54, 55, 57, 58, 60, 61, 63, 64, 66, 67, 68, 69, 70, 71, 75, 76, 78], "branches": [[54, 55], [54, 57], [57, 58], [57, 60]]}

import pytest
from unittest.mock import patch
from cookiecutter.prompt import read_user_choice

def test_read_user_choice_valid_selection(monkeypatch):
    options = ['Option 1', 'Option 2', 'Option 3']
    var_name = 'Test Variable'
    
    # Simulate user input
    monkeypatch.setattr('click.prompt', lambda *args, **kwargs: '1')
    
    result = read_user_choice(var_name, options)
    assert result == 'Option 1'

def test_read_user_choice_empty_options():
    with pytest.raises(ValueError):
        read_user_choice('Test Variable', [])

def test_read_user_choice_invalid_options_type():
    with pytest.raises(TypeError):
        read_user_choice('Test Variable', 'not a list')

def test_read_user_choice_default_selection(monkeypatch):
    options = ['Option 1', 'Option 2', 'Option 3']
    var_name = 'Test Variable'
    
    # Simulate user input
    monkeypatch.setattr('click.prompt', lambda *args, **kwargs: '2')
    
    result = read_user_choice(var_name, options)
    assert result == 'Option 2'
