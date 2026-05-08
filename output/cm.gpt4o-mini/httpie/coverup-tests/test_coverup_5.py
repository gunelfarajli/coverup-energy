# file: httpie/client.py:300-324
# asked: {"lines": [300, 317, 318, 320, 321, 323, 324], "branches": []}
# gained: {"lines": [300, 317, 318, 320, 321, 323, 324], "branches": []}

import pytest
from urllib.parse import urlparse, urlunparse
from httpie.client import ensure_path_as_is

@pytest.mark.parametrize("orig_url, prepped_url, expected", [
    ('http://foo/../', 'http://foo/?foo=bar', 'http://foo/../?foo=bar'),
    ('http://example.com/path/to/resource', 'http://example.com/another/path?query=1', 'http://example.com/path/to/resource?query=1'),
    ('http://example.com/abc/def', 'http://example.com/xyz?foo=bar', 'http://example.com/abc/def?foo=bar'),
    ('http://example.com/..', 'http://example.com/path?query=1', 'http://example.com/..?query=1'),
])
def test_ensure_path_as_is(orig_url, prepped_url, expected):
    result = ensure_path_as_is(orig_url, prepped_url)
    assert result == expected
