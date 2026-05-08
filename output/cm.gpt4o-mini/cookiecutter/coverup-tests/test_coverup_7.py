# file: cookiecutter/replay.py:39-52
# asked: {"lines": [39, 41, 42, 44, 46, 47, 49, 50, 52], "branches": [[41, 42], [41, 44], [49, 50], [49, 52]]}
# gained: {"lines": [39, 41, 42, 44, 46, 47, 49, 50, 52], "branches": [[41, 42], [41, 44], [49, 50], [49, 52]]}

import json
import pytest
from unittest.mock import mock_open, patch

# Assuming the load function is in a module named replay
from cookiecutter.replay import load

def test_load_invalid_template_name():
    with pytest.raises(TypeError, match='Template name is required to be of type str'):
        load('some/replay/dir', 123)

def test_load_file_not_found():
    with patch('builtins.open', side_effect=FileNotFoundError):
        with pytest.raises(FileNotFoundError):
            load('some/replay/dir', 'non_existent_template.json')

def test_load_missing_cookiecutter_key():
    mock_data = json.dumps({'some_key': 'some_value'})
    with patch('builtins.open', mock_open(read_data=mock_data)):
        with pytest.raises(ValueError, match='Context is required to contain a cookiecutter key'):
            load('some/replay/dir', 'template.json')

def test_load_success():
    mock_data = json.dumps({'cookiecutter': {'key': 'value'}})
    with patch('builtins.open', mock_open(read_data=mock_data)):
        result = load('some/replay/dir', 'template.json')
        assert result == {'cookiecutter': {'key': 'value'}}
