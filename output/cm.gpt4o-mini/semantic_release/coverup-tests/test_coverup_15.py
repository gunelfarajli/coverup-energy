# file: semantic_release/hvcs.py:502-508
# asked: {"lines": [508], "branches": []}
# gained: {"lines": [508], "branches": []}

import pytest
from unittest.mock import MagicMock, patch
from semantic_release.hvcs import get_hvcs

@pytest.fixture
def mock_get_hvcs(monkeypatch):
    mock_hvcs = MagicMock()
    mock_hvcs.token.return_value = "mock_token"
    monkeypatch.setattr("semantic_release.hvcs.get_hvcs", lambda: mock_hvcs)

def test_check_token_with_valid_token(mock_get_hvcs):
    from semantic_release.hvcs import check_token
    assert check_token() is True

def test_check_token_with_no_token(monkeypatch):
    mock_hvcs = MagicMock()
    mock_hvcs.token.return_value = None
    monkeypatch.setattr("semantic_release.hvcs.get_hvcs", lambda: mock_hvcs)
    
    from semantic_release.hvcs import check_token
    assert check_token() is False
