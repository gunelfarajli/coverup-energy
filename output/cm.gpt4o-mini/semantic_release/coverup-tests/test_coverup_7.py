# file: semantic_release/hvcs.py:274-314
# asked: {"lines": [274, 275, 276, 277, 291, 293, 294, 295, 297, 298, 299, 300, 301, 302, 304, 307, 308, 311, 312, 313, 314], "branches": [[294, 295], [294, 297]]}
# gained: {"lines": [274, 275, 276, 277, 291, 293, 294, 295, 297, 298, 299, 300, 301, 302, 304, 307, 308, 311, 312, 313, 314], "branches": [[294, 295], [294, 297]]}

import pytest
from unittest.mock import patch, mock_open
from requests.exceptions import HTTPError
from semantic_release.hvcs import Github

@pytest.fixture
def mock_session():
    with patch('semantic_release.hvcs.Github.session') as mock:
        yield mock

def test_upload_asset_success(mock_session):
    mock_response = mock_session().post.return_value
    mock_response.status_code = 200
    mock_response.url = "https://uploads.github.com/repos/owner/repo/releases/1/assets"
    
    with patch("builtins.open", mock_open(read_data=b"data")):
        result = Github.upload_asset("owner", "repo", 1, "file.txt", "label")
    
    assert result is True
    mock_session().post.assert_called_once()
    assert mock_session().post.call_args[1]['params']['name'] == 'file.txt'
    assert mock_session().post.call_args[1]['params']['label'] == 'label'

def test_upload_asset_no_content_type(mock_session):
    mock_response = mock_session().post.return_value
    mock_response.status_code = 200
    mock_response.url = "https://uploads.github.com/repos/owner/repo/releases/1/assets"
    
    with patch("builtins.open", mock_open(read_data=b"data")):
        with patch('mimetypes.guess_type', return_value=(None, None)):
            result = Github.upload_asset("owner", "repo", 1, "file.txt", "label")
    
    assert result is True
    assert mock_session().post.call_args[1]['headers']['Content-Type'] == 'application/octet-stream'

def test_upload_asset_failure(mock_session):
    mock_session().post.side_effect = HTTPError("Upload failed")
    
    with patch("builtins.open", mock_open(read_data=b"data")):
        result = Github.upload_asset("owner", "repo", 1, "file.txt", "label")
    
    assert result is False
    mock_session().post.assert_called_once()
