# file: semantic_release/hvcs.py:96-104
# asked: {"lines": [96, 97, 102, 103, 104], "branches": []}
# gained: {"lines": [96, 97, 102, 103, 104], "branches": []}

import pytest
from unittest.mock import patch
from semantic_release.hvcs import Github

@pytest.fixture
def mock_config_with_custom_domain():
    with patch('semantic_release.settings.config.get') as mock_get:
        mock_get.return_value = 'custom.domain.com'
        yield

@pytest.fixture
def mock_config_with_default_domain():
    with patch('semantic_release.settings.config.get') as mock_get:
        mock_get.return_value = None
        yield

def test_github_domain_with_custom_domain(mock_config_with_custom_domain):
    domain = Github.domain()
    assert domain == 'custom.domain.com'

def test_github_domain_with_default_domain(mock_config_with_default_domain):
    Github.DEFAULT_DOMAIN = 'default.domain.com'  # Set the default domain for the test
    domain = Github.domain()
    assert domain == 'default.domain.com'
