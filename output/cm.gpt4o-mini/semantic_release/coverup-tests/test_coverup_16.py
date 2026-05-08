# file: semantic_release/hvcs.py:245-272
# asked: {"lines": [259, 260, 261, 263, 264, 265, 266, 267, 268, 270, 272], "branches": [[263, 264], [263, 272], [266, 267], [266, 270]]}
# gained: {"lines": [259, 260, 261, 263, 264, 265, 266, 267, 268, 272], "branches": [[263, 264], [263, 272], [266, 267]]}

import pytest
from unittest.mock import patch
from semantic_release.hvcs import Github

@pytest.fixture
def mock_github_methods(mocker):
    mocker.patch.object(Github, 'create_release', return_value=False)
    mocker.patch.object(Github, 'get_release', return_value=123)
    mocker.patch.object(Github, 'edit_release', return_value=True)

def test_post_release_changelog_updates_existing_release(mock_github_methods):
    owner = "test_owner"
    repo = "test_repo"
    version = "1.0.0"
    changelog = "Initial release"

    with patch('semantic_release.hvcs.logger.debug') as mock_logger:
        result = Github.post_release_changelog(owner, repo, version, changelog)

    assert result is True
    mock_logger.assert_any_call("Unsuccessful, looking for an existing release to update")
    mock_logger.assert_any_call("Updating release 123")

def test_post_release_changelog_creates_new_release(mock_github_methods):
    owner = "test_owner"
    repo = "test_repo"
    version = "1.0.1"
    changelog = "Second release"

    # Change the mock to simulate a successful creation
    Github.create_release.return_value = True

    with patch('semantic_release.hvcs.logger.debug') as mock_logger:
        result = Github.post_release_changelog(owner, repo, version, changelog)

    assert result is True
    mock_logger.assert_any_call("Attempting to create release for v1.0.1")
