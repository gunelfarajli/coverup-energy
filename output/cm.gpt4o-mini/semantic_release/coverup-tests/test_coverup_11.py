# file: semantic_release/hvcs.py:442-452
# asked: {"lines": [442, 451, 452], "branches": []}
# gained: {"lines": [442, 451, 452], "branches": []}

import pytest
from unittest.mock import patch, MagicMock
from semantic_release.hvcs import check_build_status

@pytest.fixture
def mock_get_hvcs():
    with patch('semantic_release.hvcs.get_hvcs') as mock:
        yield mock

def test_check_build_status_success(mock_get_hvcs):
    # Arrange
    owner = "test_owner"
    repository = "test_repo"
    ref = "test_ref"
    mock_hvcs_instance = MagicMock()
    mock_hvcs_instance.check_build_status.return_value = True
    mock_get_hvcs.return_value = mock_hvcs_instance

    # Act
    result = check_build_status(owner, repository, ref)

    # Assert
    mock_get_hvcs.assert_called_once()
    mock_hvcs_instance.check_build_status.assert_called_once_with(owner, repository, ref)
    assert result is True

def test_check_build_status_failure(mock_get_hvcs):
    # Arrange
    owner = "test_owner"
    repository = "test_repo"
    ref = "test_ref"
    mock_hvcs_instance = MagicMock()
    mock_hvcs_instance.check_build_status.return_value = False
    mock_get_hvcs.return_value = mock_hvcs_instance

    # Act
    result = check_build_status(owner, repository, ref)

    # Assert
    mock_get_hvcs.assert_called_once()
    mock_hvcs_instance.check_build_status.assert_called_once_with(owner, repository, ref)
    assert result is False
