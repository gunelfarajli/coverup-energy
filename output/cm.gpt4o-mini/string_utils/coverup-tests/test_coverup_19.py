# file: string_utils/validation.py:434-448
# asked: {"lines": [448], "branches": []}
# gained: {"lines": [448], "branches": []}

import pytest
from string_utils.validation import is_ip, is_ip_v4, is_ip_v6

def test_is_ip_v4_valid(monkeypatch):
    assert is_ip_v4('255.200.100.75') is True

def test_is_ip_v4_invalid_format(monkeypatch):
    assert is_ip_v4('1.2.3') is False

def test_is_ip_v4_invalid_range(monkeypatch):
    assert is_ip_v4('255.200.100.999') is False

def test_is_ip_v6_valid(monkeypatch):
    assert is_ip_v6('2001:db8:85a3:0000:0000:8a2e:370:7334') is True

def test_is_ip_v6_invalid_character(monkeypatch):
    assert is_ip_v6('2001:db8:85a3:0000:0000:8a2e:370:?') is False

def test_is_ip_valid_v4(monkeypatch):
    assert is_ip('255.200.100.75') is True

def test_is_ip_valid_v6(monkeypatch):
    assert is_ip('2001:db8:85a3:0000:0000:8a2e:370:7334') is True

def test_is_ip_invalid_v4(monkeypatch):
    assert is_ip('1.2.3') is False

def test_is_ip_invalid_v6(monkeypatch):
    assert is_ip('2001:db8:85a3:0000:0000:8a2e:370:?') is False

def test_is_ip_invalid_format(monkeypatch):
    assert is_ip('invalid_ip_string') is False
