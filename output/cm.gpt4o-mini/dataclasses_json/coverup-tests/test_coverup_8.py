# file: dataclasses_json/undefined.py:193-201
# asked: {"lines": [195, 196, 197, 198, 199, 200, 201], "branches": [[198, 199], [198, 201]]}
# gained: {"lines": [195, 196, 197, 198, 199, 200, 201], "branches": [[198, 199]]}

import pytest
from dataclasses import dataclass
from dataclasses_json import dataclass_json, CatchAll
from dataclasses_json.undefined import _CatchAllUndefinedParameters

@dataclass_json
@dataclass
class TestClass:
    name: str
    catch_all: CatchAll = None

def test_handle_to_dict_with_valid_catch_all(mocker):
    obj = TestClass(name="Test", catch_all={})
    kvs = {'catch_all': {'key1': 'value1', 'key2': 'value2'}}
    
    # Mock the _get_catch_all_field method to return the catch_all field
    mocker.patch.object(_CatchAllUndefinedParameters, '_get_catch_all_field', return_value=_CatchAllUndefinedParameters._get_catch_all_field(TestClass))
    
    result = _CatchAllUndefinedParameters.handle_to_dict(obj, kvs)
    
    assert result == {'key1': 'value1', 'key2': 'value2'}  # Check if the catch_all values are updated correctly
    assert 'catch_all' not in result  # Ensure the catch_all key is removed from the result

def test_handle_to_dict_with_empty_catch_all(mocker):
    obj = TestClass(name="Test", catch_all={})
    kvs = {'catch_all': {}}
    
    # Mock the _get_catch_all_field method to return the catch_all field
    mocker.patch.object(_CatchAllUndefinedParameters, '_get_catch_all_field', return_value=_CatchAllUndefinedParameters._get_catch_all_field(TestClass))
    
    result = _CatchAllUndefinedParameters.handle_to_dict(obj, kvs)
    
    assert result == {}  # Check if the result is empty when catch_all is empty
