# file: pysnooper/variables.py:124-133
# asked: {"lines": [126, 127, 128, 129, 131, 133], "branches": [[126, 127], [126, 128], [128, 129], [128, 131]]}
# gained: {"lines": [126, 127, 128, 129, 131, 133], "branches": [[126, 127], [126, 128], [128, 129], [128, 131]]}

import pytest
from unittest.mock import MagicMock
from pysnooper.variables import Exploding, BaseVariable

class MockSource:
    def __str__(self):
        return "mock_source"

@pytest.fixture
def setup_exploding(monkeypatch):
    # Mocking the Keys, Indices, and Attrs classes
    mock_keys = MagicMock()
    mock_indices = MagicMock()
    mock_attrs = MagicMock()
    
    monkeypatch.setattr('pysnooper.variables.Keys', mock_keys)
    monkeypatch.setattr('pysnooper.variables.Indices', mock_indices)
    monkeypatch.setattr('pysnooper.variables.Attrs', mock_attrs)

    # Create an instance of Exploding with a mock source
    exploding_instance = Exploding(source=str(MockSource()))
    return exploding_instance, mock_keys, mock_indices, mock_attrs

def test_items_with_mapping(setup_exploding):
    exploding_instance, mock_keys, _, _ = setup_exploding
    main_value = {'key1': 'value1', 'key2': 'value2'}
    
    exploding_instance._items(main_value)
    
    mock_keys.assert_called_once_with(exploding_instance.source, exploding_instance.exclude)
    mock_keys()._items.assert_called_once_with(main_value, False)

def test_items_with_sequence(setup_exploding):
    exploding_instance, _, mock_indices, _ = setup_exploding
    main_value = ['item1', 'item2', 'item3']
    
    exploding_instance._items(main_value)
    
    mock_indices.assert_called_once_with(exploding_instance.source, exploding_instance.exclude)
    mock_indices()._items.assert_called_once_with(main_value, False)

def test_items_with_other_type(setup_exploding):
    exploding_instance, _, _, mock_attrs = setup_exploding
    main_value = 42  # An integer, which is neither Mapping nor Sequence
    
    exploding_instance._items(main_value)
    
    mock_attrs.assert_called_once_with(exploding_instance.source, exploding_instance.exclude)
    mock_attrs()._items.assert_called_once_with(main_value, False)
