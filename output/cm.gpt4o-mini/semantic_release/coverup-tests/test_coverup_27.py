# file: semantic_release/hvcs.py:316-342
# asked: {"lines": [340], "branches": [[339, 340]]}
# gained: {"lines": [340], "branches": [[339, 340]]}

import os
import pytest
from unittest.mock import patch, mock_open
from semantic_release.hvcs import Github

@pytest.fixture
def mock_get_release():
    with patch.object(Github, 'get_release', return_value=123) as mock:
        yield mock

@pytest.fixture
def mock_upload_asset_failure():
    with patch.object(Github, 'upload_asset', return_value=False) as mock:
        yield mock

@pytest.fixture
def mock_upload_asset_success():
    with patch.object(Github, 'upload_asset', return_value=True) as mock:
        yield mock

@pytest.fixture
def mock_listdir():
    with patch('os.listdir', return_value=['file1.txt', 'file2.txt']):
        yield

@pytest.fixture
def mock_open_file():
    m = mock_open(read_data=b'file content')
    with patch('builtins.open', m):
        yield m

def test_upload_dists_success(mock_get_release, mock_upload_asset_success, mock_listdir, mock_open_file):
    owner = "owner"
    repo = "repo"
    version = "1.0.0"
    path = "dist"

    result = Github.upload_dists(owner, repo, version, path)

    assert result is True
    mock_get_release.assert_called_once_with(owner, repo, 'v1.0.0')
    assert mock_upload_asset_success.call_count == 2  # Two files are uploaded

def test_upload_dists_failure_on_asset_upload(mock_get_release, mock_upload_asset_failure, mock_listdir, mock_open_file):
    owner = "owner"
    repo = "repo"
    version = "1.0.0"
    path = "dist"

    result = Github.upload_dists(owner, repo, version, path)

    assert result is False
    mock_get_release.assert_called_once_with(owner, repo, 'v1.0.0')
    assert mock_upload_asset_failure.call_count == 2  # Two files attempted to upload
