# file: semantic_release/hvcs.py:469-481
# asked: {"lines": [481], "branches": []}
# gained: {"lines": [481], "branches": []}

import pytest
from unittest.mock import MagicMock, patch
from semantic_release.hvcs import upload_to_release

@pytest.fixture
def mock_get_hvcs():
    with patch('semantic_release.hvcs.get_hvcs') as mock:
        yield mock

def test_upload_to_release_success(mock_get_hvcs):
    # Arrange
    mock_hvcs_instance = MagicMock()
    mock_get_hvcs.return_value = mock_hvcs_instance
    mock_hvcs_instance.upload_dists.return_value = True

    owner = "test_owner"
    repository = "test_repo"
    version = "1.0.0"
    path = "/path/to/dist"

    # Act
    result = upload_to_release(owner, repository, version, path)

    # Assert
    assert result is True
    mock_hvcs_instance.upload_dists.assert_called_once_with(owner, repository, version, path)

def test_upload_to_release_failure(mock_get_hvcs):
    # Arrange
    mock_hvcs_instance = MagicMock()
    mock_get_hvcs.return_value = mock_hvcs_instance
    mock_hvcs_instance.upload_dists.return_value = False

    owner = "test_owner"
    repository = "test_repo"
    version = "1.0.0"
    path = "/path/to/dist"

    # Act
    result = upload_to_release(owner, repository, version, path)

    # Assert
    assert result is False
    mock_hvcs_instance.upload_dists.assert_called_once_with(owner, repository, version, path)
