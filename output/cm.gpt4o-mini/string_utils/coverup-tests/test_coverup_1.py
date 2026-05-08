# file: string_utils/generation.py:21-38
# asked: {"lines": [21, 33, 35, 36, 38], "branches": [[35, 36], [35, 38]]}
# gained: {"lines": [21, 33, 35, 36, 38], "branches": [[35, 36], [35, 38]]}

import pytest
from string_utils.generation import uuid

def test_uuid_default_format():
    result = uuid()
    assert isinstance(result, str)
    assert len(result) == 36  # UUIDs are 36 characters long
    assert result.count('-') == 4  # UUIDs have 4 hyphens

def test_uuid_hex_format():
    result = uuid(as_hex=True)
    assert isinstance(result, str)
    assert len(result) == 32  # Hex UUIDs are 32 characters long
    assert all(c in '0123456789abcdef' for c in result)  # Ensure all characters are valid hex
