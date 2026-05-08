# file: string_utils/validation.py:418-431
# asked: {"lines": [431], "branches": []}
# gained: {"lines": [431], "branches": []}

import pytest
from string_utils.validation import is_ip_v6

def test_is_ip_v6_valid():
    assert is_ip_v6('2001:db8:85a3:0000:0000:8a2e:370:7334') is True

def test_is_ip_v6_invalid_characters():
    assert is_ip_v6('2001:db8:85a3:0000:0000:8a2e:370:?') is False

def test_is_ip_v6_empty_string():
    assert is_ip_v6('') is False

def test_is_ip_v6_none():
    assert is_ip_v6(None) is False

def test_is_ip_v6_spaces():
    assert is_ip_v6('   ') is False

def test_is_ip_v6_invalid_format():
    assert is_ip_v6('2001:db8:85a3:0000:0000:8a2e:370:7334:') is False
    assert is_ip_v6('2001:db8:85a3:0000:0000:8a2e:370:7334:1234') is False
    assert is_ip_v6('2001:db8:85a3:0000:0000:8a2e:370:7334:abcd') is False
