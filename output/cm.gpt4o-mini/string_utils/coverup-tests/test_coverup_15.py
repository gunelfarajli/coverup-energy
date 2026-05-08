# file: string_utils/validation.py:345-365
# asked: {"lines": [359, 360, 361, 362, 363, 365], "branches": [[359, 360], [359, 365]]}
# gained: {"lines": [359, 360, 361, 362, 363, 365], "branches": [[359, 360], [359, 365]]}

import pytest
import json
from string_utils.validation import is_json, is_full_string

@pytest.mark.parametrize("input_string, expected", [
    ('{"name": "Peter"}', True),  # valid JSON object
    ('[1, 2, 3]', True),           # valid JSON array
    ('{nope}', False),             # invalid JSON
    ('', False),                   # empty string
    (None, False),                 # None input
    (' ', False),                  # whitespace string
    ('{"key": "value", "list": [1, 2, 3]}', True),  # complex valid JSON
    ('[{"key": "value"}, {"key2": "value2"}]', True),  # array of objects
    ('{"key": "value", "invalid": }', False),  # invalid JSON with missing value
])
def test_is_json(monkeypatch, input_string, expected):
    # Mocking is_full_string to control its output
    monkeypatch.setattr('string_utils.validation.is_full_string', lambda x: True if x else False)
    
    # Test the is_json function
    assert is_json(input_string) == expected
