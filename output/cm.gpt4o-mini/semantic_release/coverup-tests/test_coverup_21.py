# file: semantic_release/hvcs.py:67-87
# asked: {"lines": [76, 77, 78, 83, 86, 87], "branches": []}
# gained: {"lines": [76, 77, 78, 83, 86, 87], "branches": []}

import pytest
from requests import Request, Session
from semantic_release.hvcs import TokenAuth

@pytest.fixture
def token_auth():
    return TokenAuth(token="test_token")

def test_eq_same_token(token_auth):
    other = TokenAuth(token="test_token")
    assert token_auth == other

def test_eq_different_token(token_auth):
    other = TokenAuth(token="different_token")
    assert token_auth != other

def test_eq_other_is_none(token_auth):
    assert token_auth != None

def test_ne_same_token(token_auth):
    other = TokenAuth(token="test_token")
    assert not (token_auth != other)

def test_call_sets_authorization_header(token_auth):
    request = Request(method='GET', url='http://example.com')
    token_auth(request)
    assert request.headers["Authorization"] == "token test_token"

def test_call_with_session(token_auth):
    session = Session()
    request = Request(method='GET', url='http://example.com')
    prepared_request = session.prepare_request(request)
    token_auth(prepared_request)
    assert prepared_request.headers["Authorization"] == "token test_token"
