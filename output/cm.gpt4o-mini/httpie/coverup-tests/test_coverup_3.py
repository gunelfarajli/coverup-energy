# file: httpie/client.py:135-144
# asked: {"lines": [135, 136, 139, 140, 141, 142, 144], "branches": []}
# gained: {"lines": [135, 136, 139, 140, 141, 142, 144], "branches": []}

import pytest
import http.client
from httpie.client import max_headers

def test_max_headers_with_limit(monkeypatch):
    # Arrange
    original_limit = http.client._MAXHEADERS
    limit = 10

    # Act
    with max_headers(limit):
        # Assert
        assert http.client._MAXHEADERS == limit

    # Assert after context manager
    assert http.client._MAXHEADERS == original_limit

def test_max_headers_with_none(monkeypatch):
    # Arrange
    original_limit = http.client._MAXHEADERS

    # Act
    with max_headers(None):
        # Assert
        assert http.client._MAXHEADERS == float('Inf')

    # Assert after context manager
    assert http.client._MAXHEADERS == original_limit
