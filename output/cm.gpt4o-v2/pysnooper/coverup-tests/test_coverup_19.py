# file: pysnooper/variables.py:111-121
# asked: {"lines": [111, 112, 114, 115, 117, 118, 119, 120, 121], "branches": []}
# gained: {"lines": [111, 112, 114, 115, 117, 118, 119, 120, 121], "branches": []}

import pytest
from pysnooper.variables import Indices

def test_indices_getitem():
    source = 'some_source'
    indices = Indices(source)
    sliced_indices = indices[slice(1, 3)]
    
    assert isinstance(sliced_indices, Indices)
    assert sliced_indices._slice == slice(1, 3)

def test_indices_keys():
    source = 'some_source'
    indices = Indices(source)
    indices._slice = slice(1, 3)
    main_value = [10, 20, 30, 40]
    
    keys = indices._keys(main_value)
    
    assert list(keys) == [1, 2]
