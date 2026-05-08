# file: semantic_release/hvcs.py:106-116
# asked: {"lines": [114, 115, 116], "branches": []}
# gained: {"lines": [114, 115, 116], "branches": []}

import pytest
from unittest.mock import patch
from semantic_release.hvcs import Github

@pytest.fixture
def mock_config(monkeypatch):
    monkeypatch.setattr('semantic_release.settings.config', {
        'hvcs_domain': None
    })

def test_api_url_default_domain(mock_config):
    expected_url = "https://api.github.com"
    assert Github.api_url() == expected_url

def test_api_url_custom_domain(monkeypatch):
    monkeypatch.setattr('semantic_release.settings.config.get', lambda key: "custom.domain.com" if key == "hvcs_domain" else None)
    expected_url = "https://custom.domain.com"
    assert Github.api_url() == expected_url
