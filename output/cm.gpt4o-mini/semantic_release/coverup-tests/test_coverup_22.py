# file: semantic_release/hvcs.py:145-166
# asked: {"lines": [158, 159, 160, 161, 163, 164, 165, 166], "branches": []}
# gained: {"lines": [158, 159, 160, 161, 163, 164, 165, 166], "branches": []}

import pytest
from unittest.mock import patch, Mock
from requests import Response, HTTPError
from semantic_release.hvcs import Github

@pytest.fixture
def mock_session():
    with patch.object(Github, 'session') as mock:
        yield mock

def test_check_build_status_success(mock_session):
    # Arrange
    owner = "owner"
    repo = "repo"
    ref = "commit_sha"
    mock_response = Mock(spec=Response)
    mock_response.json.return_value = {"state": "success"}
    mock_session.return_value.get.return_value = mock_response

    # Act
    result = Github.check_build_status(owner, repo, ref)

    # Assert
    assert result is True
    mock_session.return_value.get.assert_called_once()

def test_check_build_status_failure(mock_session):
    # Arrange
    owner = "owner"
    repo = "repo"
    ref = "commit_sha"
    mock_response = Mock(spec=Response)
    mock_response.json.return_value = {"state": "failure"}
    mock_session.return_value.get.return_value = mock_response

    # Act
    result = Github.check_build_status(owner, repo, ref)

    # Assert
    assert result is False
    mock_session.return_value.get.assert_called_once()

def test_check_build_status_http_error(mock_session):
    # Arrange
    owner = "owner"
    repo = "repo"
    ref = "commit_sha"
    mock_session.return_value.get.side_effect = HTTPError("HTTP Error")

    # Act
    result = Github.check_build_status(owner, repo, ref)

    # Assert
    assert result is False
    mock_session.return_value.get.assert_called_once()
