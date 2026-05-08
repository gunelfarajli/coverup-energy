# file: semantic_release/hvcs.py:316-342
# asked: {"lines": [329, 330, 331, 332, 335, 336, 337, 339, 340, 342], "branches": [[330, 331], [330, 335], [336, 337], [336, 342], [339, 336], [339, 340]]}
# gained: {"lines": [329, 330, 331, 332, 335, 336, 337, 339, 342], "branches": [[330, 331], [330, 335], [336, 337], [336, 342], [339, 336]]}

import os
import pytest
from unittest.mock import patch, MagicMock
from semantic_release.hvcs import Github

@pytest.fixture
def mock_get_release():
    with patch.object(Github, 'get_release', return_value=123) as mock:
        yield mock

@pytest.fixture
def mock_upload_asset():
    with patch.object(Github, 'upload_asset', return_value=True) as mock:
        yield mock

def test_upload_dists_success(mock_get_release, mock_upload_asset, tmp_path):
    # Arrange
    owner = "test_owner"
    repo = "test_repo"
    version = "1.0.0"
    path = tmp_path / "dist"
    path.mkdir()
    (path / "file1.txt").write_text("This is a test file.")
    (path / "file2.txt").write_text("This is another test file.")

    # Act
    result = Github.upload_dists(owner, repo, version, str(path))

    # Assert
    assert result is True
    mock_get_release.assert_called_once_with(owner, repo, f"v{version}")
    assert mock_upload_asset.call_count == 2

def test_upload_dists_no_release(mock_get_release, tmp_path):
    # Arrange
    owner = "test_owner"
    repo = "test_repo"
    version = "1.0.0"
    path = tmp_path / "dist"
    path.mkdir()

    mock_get_release.return_value = None

    # Act
    result = Github.upload_dists(owner, repo, version, str(path))

    # Assert
    assert result is False
    mock_get_release.assert_called_once_with(owner, repo, f"v{version}")
