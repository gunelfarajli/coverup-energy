# file: pysnooper/variables.py:111-121
# asked: {"lines": [111, 112, 114, 115, 117, 118, 119, 120, 121], "branches": []}
# gained: {"lines": [111, 112, 114, 115, 117, 118, 119, 120, 121], "branches": []}

import pytest
from copy import deepcopy
from pysnooper.variables import Indices

@pytest.fixture
def setup_indices():
    # Provide a valid source argument for the Indices initialization
    return Indices(source='some_source')

def test_keys_with_empty_list(setup_indices):
    main_value = []
    result = setup_indices._keys(main_value)
    assert list(result) == []

def test_keys_with_non_empty_list(setup_indices):
    main_value = [1, 2, 3]
    result = setup_indices._keys(main_value)
    assert list(result) == [0, 1, 2]

def test_getitem_with_slice(setup_indices):
    slice_item = slice(1, 3)
    result = setup_indices[slice_item]
    assert isinstance(result, Indices)
    assert result._slice == slice_item

def test_getitem_with_invalid_type(setup_indices):
    with pytest.raises(AssertionError):
        _ = setup_indices['invalid']
