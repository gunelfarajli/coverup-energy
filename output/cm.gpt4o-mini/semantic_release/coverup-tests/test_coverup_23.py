# file: semantic_release/hvcs.py:348-355
# asked: {"lines": [354, 355], "branches": []}
# gained: {"lines": [354, 355], "branches": []}

import os
import pytest
from unittest.mock import patch
from semantic_release.settings import config
from semantic_release.hvcs import Gitlab

@pytest.fixture
def mock_env_var():
    with patch.dict(os.environ, {"CI_SERVER_HOST": "mocked.gitlab.com"}):
        yield

def test_gitlab_domain_with_env_var(mock_env_var):
    assert Gitlab.domain() == "mocked.gitlab.com"

def test_gitlab_domain_without_env_var():
    with patch('semantic_release.settings.config.get') as mock_get:
        mock_get.return_value = None
        assert Gitlab.domain() == "gitlab.com"
