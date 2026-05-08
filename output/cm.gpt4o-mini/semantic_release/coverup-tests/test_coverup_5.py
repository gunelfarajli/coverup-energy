# file: semantic_release/hvcs.py:484-490
# asked: {"lines": [484, 490], "branches": []}
# gained: {"lines": [484, 490], "branches": []}

import pytest
from unittest.mock import patch, MagicMock
from semantic_release.hvcs import get_token
from semantic_release.errors import ImproperConfigurationError

@pytest.fixture
def mock_get_hvcs(mocker):
    """Fixture to mock get_hvcs function."""
    mock = mocker.patch('semantic_release.hvcs.get_hvcs')
    return mock

def test_get_token_valid(mock_get_hvcs):
    """Test get_token with a valid token."""
    mock_hvcs_instance = MagicMock()
    mock_hvcs_instance.token.return_value = 'valid_token'
    mock_get_hvcs.return_value = mock_hvcs_instance

    token = get_token()
    
    assert token == 'valid_token'
    mock_get_hvcs.assert_called_once()

def test_get_token_invalid_hvcs(mocker):
    """Test get_token raises ImproperConfigurationError for invalid hvcs."""
    mocker.patch('semantic_release.hvcs.get_hvcs', side_effect=ImproperConfigurationError)

    with pytest.raises(ImproperConfigurationError):
        get_token()
