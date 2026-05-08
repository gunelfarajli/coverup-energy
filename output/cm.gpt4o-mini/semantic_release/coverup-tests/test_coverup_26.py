# file: semantic_release/hvcs.py:245-272
# asked: {"lines": [270], "branches": [[266, 270]]}
# gained: {"lines": [270], "branches": [[266, 270]]}

import pytest
from unittest.mock import patch, MagicMock
from semantic_release.hvcs import Github

@pytest.fixture
def mock_github():
    with patch('semantic_release.hvcs.Github') as mock:
        yield mock

def test_post_release_changelog_create_success(mock_github):
    mock_github.create_release.return_value = True
    result = Github.post_release_changelog('owner', 'repo', '1.0.0', 'Changelog content')
    assert result is True
    mock_github.create_release.assert_called_once_with('owner', 'repo', 'v1.0.0', 'Changelog content')
    mock_github.get_release.assert_not_called()
    mock_github.edit_release.assert_not_called()

def test_post_release_changelog_update_success(mock_github):
    mock_github.create_release.return_value = False
    mock_github.get_release.return_value = 123
    mock_github.edit_release.return_value = True
    result = Github.post_release_changelog('owner', 'repo', '1.0.0', 'Changelog content')
    assert result is True
    mock_github.create_release.assert_called_once_with('owner', 'repo', 'v1.0.0', 'Changelog content')
    mock_github.get_release.assert_called_once_with('owner', 'repo', 'v1.0.0')
    mock_github.edit_release.assert_called_once_with('owner', 'repo', 123, 'Changelog content')

def test_post_release_changelog_update_failure(mock_github):
    mock_github.create_release.return_value = False
    mock_github.get_release.return_value = None
    result = Github.post_release_changelog('owner', 'repo', '1.0.0', 'Changelog content')
    assert result is False
    mock_github.create_release.assert_called_once_with('owner', 'repo', 'v1.0.0', 'Changelog content')
    mock_github.get_release.assert_called_once_with('owner', 'repo', 'v1.0.0')
    mock_github.edit_release.assert_not_called()
