# file: string_utils/validation.py:177-201
# asked: {"lines": [193, 194, 196, 198, 199, 201], "branches": [[193, 194], [193, 196], [198, 199], [198, 201]]}
# gained: {"lines": [193, 194, 196, 198, 199, 201], "branches": [[193, 194], [193, 196], [198, 199], [198, 201]]}

import pytest
import re
from string_utils.validation import is_url, is_full_string

URL_RE = re.compile(r'^(http|https|ftp)://[^\s/$.?#].[^\s]*$')

def test_is_url_invalid_empty_string():
    assert not is_url('')

def test_is_url_invalid_none():
    assert not is_url(None)

def test_is_url_invalid_whitespace():
    assert not is_url('   ')

def test_is_url_invalid_scheme():
    assert not is_url('ftp://example.com', allowed_schemes=['http', 'https'])

def test_is_url_valid_with_allowed_schemes():
    assert is_url('http://example.com', allowed_schemes=['http', 'https'])
    assert is_url('https://example.com', allowed_schemes=['http', 'https'])

def test_is_url_invalid_with_allowed_schemes():
    assert not is_url('http://example.com', allowed_schemes=['ftp'])
    assert not is_url('https://example.com', allowed_schemes=['ftp'])

def test_is_url_valid_without_allowed_schemes():
    assert is_url('http://example.com')
    assert is_url('https://example.com')
