# file: httpie/client.py:181-194
# asked: {"lines": [181, 182, 183, 184, 189, 190, 192, 193, 194], "branches": [[183, 184], [183, 194], [184, 189], [184, 193], [190, 192], [190, 193]]}
# gained: {"lines": [181, 182, 183, 184, 189, 190, 192, 193, 194], "branches": [[183, 184], [183, 194], [184, 189], [184, 193], [190, 192]]}

import pytest
from httpie.cli.dicts import RequestHeadersDict
from httpie.client import finalize_headers

@pytest.fixture
def headers_dict():
    return RequestHeadersDict({
        'Content-Type': ' application/json ',
        'Authorization': None,
        'User-Agent': 'httpie/1.0.3'
    })

def test_finalize_headers_with_valid_values(headers_dict):
    result = finalize_headers(headers_dict)
    assert result['Content-Type'] == b'application/json'
    assert result['Authorization'] is None
    assert result['User-Agent'] == b'httpie/1.0.3'

def test_finalize_headers_with_leading_trailing_spaces(headers_dict):
    headers_dict['Custom-Header'] = '   custom value   '
    result = finalize_headers(headers_dict)
    assert result['Custom-Header'] == b'custom value'
