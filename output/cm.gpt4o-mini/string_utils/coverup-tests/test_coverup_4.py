# file: string_utils/generation.py:63-85
# asked: {"lines": [63, 78, 79, 81, 82, 83, 85], "branches": [[78, 79], [78, 81]]}
# gained: {"lines": [63, 78, 79, 81, 82, 83, 85], "branches": [[78, 79], [78, 81]]}

import pytest
from string_utils.generation import secure_random_hex

def test_secure_random_hex_valid():
    byte_count = 16
    result = secure_random_hex(byte_count)
    assert isinstance(result, str)
    assert len(result) == byte_count * 2  # Hex string should be double the byte count

def test_secure_random_hex_invalid_type():
    with pytest.raises(ValueError, match='byte_count must be >= 1'):
        secure_random_hex('a')

def test_secure_random_hex_invalid_negative():
    with pytest.raises(ValueError, match='byte_count must be >= 1'):
        secure_random_hex(0)

def test_secure_random_hex_invalid_zero():
    with pytest.raises(ValueError, match='byte_count must be >= 1'):
        secure_random_hex(-1)

def test_secure_random_hex_edge_case():
    result = secure_random_hex(1)
    assert isinstance(result, str)
    assert len(result) == 2  # Hex string for 1 byte should be 2 characters
