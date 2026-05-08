# file: semantic_release/hvcs.py:221-243
# asked: {"lines": [221, 222, 223, 235, 236, 237, 238, 240, 241, 242, 243], "branches": []}
# gained: {"lines": [221, 222, 223, 235, 236, 237, 238, 240, 241, 242, 243], "branches": []}

import pytest
from unittest.mock import patch, MagicMock
from requests import HTTPError
from semantic_release.hvcs import Github

@pytest.fixture
def mock_session():
    with patch('semantic_release.hvcs.Github.session') as mock:
        yield mock

@pytest.fixture
def mock_api_url():
    with patch('semantic_release.hvcs.Github.api_url', return_value='https://api.github.com') as mock:
        yield mock

def test_edit_release_success(mock_session, mock_api_url):
    # Arrange
    owner = 'test_owner'
    repo = 'test_repo'
    release_id = 123
    changelog = 'Updated changelog'
    
    mock_post = MagicMock()
    mock_session.return_value.post = mock_post
    
    # Act
    result = Github.edit_release(owner, repo, release_id, changelog)
    
    # Assert
    mock_post.assert_called_once_with(
        'https://api.github.com/repos/test_owner/test_repo/releases/123',
        json={'body': changelog}
    )
    assert result is True

def test_edit_release_failure(mock_session, mock_api_url):
    # Arrange
    owner = 'test_owner'
    repo = 'test_repo'
    release_id = 123
    changelog = 'Updated changelog'
    
    mock_session.return_value.post.side_effect = HTTPError("Error occurred")
    
    # Act
    with patch('semantic_release.hvcs.logger') as mock_logger:
        result = Github.edit_release(owner, repo, release_id, changelog)
        
        # Assert
        mock_logger.warning.assert_called_once_with('Edit release on Github has failed: Error occurred')
        assert result is False
