# file: pysnooper/variables.py:100-108
# asked: {"lines": [102, 105, 108], "branches": []}
# gained: {"lines": [102, 105, 108], "branches": []}

import pytest
from pysnooper.variables import Keys
from pysnooper import utils

class TestKeys:
    
    @pytest.fixture
    def keys_instance(self):
        return Keys(source='dummy_source')
    
    def test_keys_method(self, keys_instance):
        test_dict = {'a': 1, 'b': 2}
        result = keys_instance._keys(test_dict)
        assert result == test_dict.keys()
    
    def test_format_key_method(self, keys_instance, mocker):
        test_key = 'test'
        mocker.patch('pysnooper.utils.get_shortish_repr', return_value='short_repr')
        result = keys_instance._format_key(test_key)
        assert result == '[short_repr]'
    
    def test_get_value_method(self, keys_instance):
        test_dict = {'a': 1, 'b': 2}
        result = keys_instance._get_value(test_dict, 'a')
        assert result == 1
