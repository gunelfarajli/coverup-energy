# file: string_utils/validation.py:368-390
# asked: {"lines": [385, 387, 388, 390], "branches": [[387, 388], [387, 390]]}
# gained: {"lines": [385, 387, 388, 390], "branches": [[387, 388], [387, 390]]}

import pytest
from string_utils.validation import is_uuid

def test_is_uuid_valid():
    assert is_uuid('6f8aa2f9-686c-4ac3-8766-5712354a04cf') is True

def test_is_uuid_invalid():
    assert is_uuid('6f8aa2f9686c4ac387665712354a04cf') is False

def test_is_uuid_hex_valid():
    assert is_uuid('6f8aa2f9686c4ac387665712354a04cf', allow_hex=True) is True

def test_is_uuid_hex_invalid():
    assert is_uuid('6f8aa2f9-686c-4ac3-8766-5712354a04c', allow_hex=True) is False

def test_is_uuid_empty_string():
    assert is_uuid('') is False

def test_is_uuid_none():
    assert is_uuid(None) is False

def test_is_uuid_invalid_format():
    assert is_uuid('invalid-uuid-format') is False
