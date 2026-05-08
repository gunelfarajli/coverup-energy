# file: semantic_release/hvcs.py:168-196
# asked: {"lines": [168, 169, 170, 182, 183, 184, 185, 186, 187, 188, 189, 190, 193, 194, 195, 196], "branches": []}
# gained: {"lines": [168, 169, 170, 182, 183, 184, 185, 186, 187, 188, 189, 190, 193, 194, 195, 196], "branches": []}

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

def test_create_release_success(mock_session, mock_api_url):
    # Arrange
    mock_post = MagicMock()
    mock_session.return_value.post = mock_post
    owner = "test_owner"
    repo = "test_repo"
    tag = "v1.0.0"
    changelog = "Initial release"

    # Act
    result = Github.create_release(owner, repo, tag, changelog)

    # Assert
    mock_post.assert_called_once_with(
        'https://api.github.com/repos/test_owner/test_repo/releases',
        json={
            'tag_name': tag,
            'name': tag,
            'body': changelog,
            'draft': False,
            'prerelease': False
        }
    )
    assert result is True

def test_create_release_failure(mock_session, mock_api_url):
    # Arrange
    mock_session.return_value.post.side_effect = HTTPError("Mocked HTTP error")
    owner = "test_owner"
    repo = "test_repo"
    tag = "v1.0.0"
    changelog = "Initial release"

    # Act
    with patch('semantic_release.hvcs.logger') as mock_logger:
        result = Github.create_release(owner, repo, tag, changelog)

    # Assert
    assert result is False
    mock_logger.warning.assert_called_once_with("Release creation on Github has failed: Mocked HTTP error")
