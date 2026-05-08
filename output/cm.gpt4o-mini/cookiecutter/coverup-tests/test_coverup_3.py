# file: cookiecutter/prompt.py:99-119
# asked: {"lines": [99, 107, 108, 110, 112, 113, 116, 118, 119], "branches": [[107, 108], [107, 110], [116, 118], [116, 119]]}
# gained: {"lines": [99, 107, 108, 110, 112, 113, 116, 118, 119], "branches": [[107, 108], [107, 110], [116, 118], [116, 119]]}

import pytest
from unittest.mock import patch
from cookiecutter.prompt import read_user_dict

def test_read_user_dict_with_valid_input(monkeypatch):
    # Simulate user input
    monkeypatch.setattr('click.prompt', lambda *args, **kwargs: '{"key": "value"}')
    
    result = read_user_dict('Enter a dictionary', {})
    assert result == '{"key": "value"}'

def test_read_user_dict_with_default(monkeypatch):
    # Simulate user input as default
    monkeypatch.setattr('click.prompt', lambda *args, **kwargs: 'default')
    
    result = read_user_dict('Enter a dictionary', {'key': 'default_value'})
    assert result == {'key': 'default_value'}

def test_read_user_dict_with_type_error():
    with pytest.raises(TypeError):
        read_user_dict('Enter a dictionary', 'not_a_dict')
