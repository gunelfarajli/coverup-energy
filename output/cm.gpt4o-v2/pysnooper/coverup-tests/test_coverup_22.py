# file: pysnooper/variables.py:124-133
# asked: {"lines": [126, 127, 128, 129, 131, 133], "branches": [[126, 127], [126, 128], [128, 129], [128, 131]]}
# gained: {"lines": [126, 127, 128, 129, 131, 133], "branches": [[126, 127], [126, 128], [128, 129], [128, 131]]}

import pytest
from collections.abc import Mapping, Sequence
from unittest.mock import MagicMock

# Assuming the classes Keys, Indices, Attrs, and BaseVariable are defined elsewhere and imported correctly
from pysnooper.variables import Exploding, Keys, Indices, Attrs

class DummyMapping(Mapping):
    def __getitem__(self, key):
        return 42

    def __iter__(self):
        return iter([])

    def __len__(self):
        return 0

class DummySequence(Sequence):
    def __getitem__(self, index):
        return 42

    def __len__(self):
        return 0

class DummyObject:
    pass

@pytest.fixture
def mock_keys(mocker):
    return mocker.patch('pysnooper.variables.Keys', autospec=True)

@pytest.fixture
def mock_indices(mocker):
    return mocker.patch('pysnooper.variables.Indices', autospec=True)

@pytest.fixture
def mock_attrs(mocker):
    return mocker.patch('pysnooper.variables.Attrs', autospec=True)

@pytest.fixture
def mock_utils(mocker):
    mocker.patch('pysnooper.variables.utils.ensure_tuple', side_effect=lambda x: x)
    mocker.patch('pysnooper.variables.needs_parentheses', return_value=False)

def test_items_mapping(mock_keys, mock_utils):
    source = "dummy_source"
    exclude = MagicMock()
    expl = Exploding(source, exclude)
    main_value = DummyMapping()

    expl._items(main_value)

    mock_keys.assert_called_once_with(source, exclude)
    mock_keys.return_value._items.assert_called_once_with(main_value, False)

def test_items_sequence(mock_indices, mock_utils):
    source = "dummy_source"
    exclude = MagicMock()
    expl = Exploding(source, exclude)
    main_value = DummySequence()

    expl._items(main_value)

    mock_indices.assert_called_once_with(source, exclude)
    mock_indices.return_value._items.assert_called_once_with(main_value, False)

def test_items_other(mock_attrs, mock_utils):
    source = "dummy_source"
    exclude = MagicMock()
    expl = Exploding(source, exclude)
    main_value = DummyObject()

    expl._items(main_value)

    mock_attrs.assert_called_once_with(source, exclude)
    mock_attrs.return_value._items.assert_called_once_with(main_value, False)
