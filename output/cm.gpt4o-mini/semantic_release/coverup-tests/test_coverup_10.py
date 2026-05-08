# file: semantic_release/hvcs.py:126-135
# asked: {"lines": [126, 127, 132, 133, 134, 135], "branches": [[133, 134], [133, 135]]}
# gained: {"lines": [126, 127, 132, 133, 134, 135], "branches": [[133, 134], [133, 135]]}

import os
import pytest
from unittest.mock import patch
from semantic_release.hvcs import Github, TokenAuth

@pytest.fixture(autouse=True)
def cleanup():
    """Fixture to clean up environment variables after tests."""
    yield
    os.environ.pop('GH_TOKEN', None)

def test_auth_with_token():
    """Test auth method when GH_TOKEN is set."""
    os.environ['GH_TOKEN'] = 'test_token'
    auth_result = Github.auth()
    assert auth_result is not None
    assert isinstance(auth_result, TokenAuth)
    assert auth_result.token == 'test_token'

def test_auth_without_token():
    """Test auth method when GH_TOKEN is not set."""
    auth_result = Github.auth()
    assert auth_result is None
