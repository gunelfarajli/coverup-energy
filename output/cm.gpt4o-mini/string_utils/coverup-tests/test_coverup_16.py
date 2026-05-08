# file: string_utils/validation.py:393-415
# asked: {"lines": [407, 408, 411, 412, 413, 415], "branches": [[407, 408], [407, 411], [411, 412], [411, 415], [412, 411], [412, 413]]}
# gained: {"lines": [407, 408, 411, 412, 413, 415], "branches": [[407, 408], [407, 411], [411, 412], [411, 415], [412, 411], [412, 413]]}

import pytest
from string_utils.validation import is_ip_v4

def test_is_ip_v4_valid_ip():
    assert is_ip_v4('192.168.1.1') is True

def test_is_ip_v4_invalid_format():
    assert is_ip_v4('256.100.50.25') is False  # 256 is out of range
    assert is_ip_v4('192.168.1') is False  # Incomplete IP
    assert is_ip_v4('192.168.1.1.1') is False  # Extra segment
    assert is_ip_v4('192.168.1.-1') is False  # Negative number

def test_is_ip_v4_non_string_input():
    assert is_ip_v4(None) is False  # None input
    assert is_ip_v4('') is False  # Empty string
    assert is_ip_v4('   ') is False  # Whitespace only
    assert is_ip_v4(123) is False  # Integer input
    assert is_ip_v4([]) is False  # List input
    assert is_ip_v4({}) is False  # Dictionary input

def test_is_ip_v4_edge_cases():
    assert is_ip_v4('0.0.0.0') is True  # Lower bound
    assert is_ip_v4('255.255.255.255') is True  # Upper bound
    assert is_ip_v4('1.1.1.1') is True  # Valid IP
    assert is_ip_v4('10.0.0.256') is False  # Out of range
    assert is_ip_v4('10.0.0.-1') is False  # Negative number
