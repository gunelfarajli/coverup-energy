# file: semantic_release/hvcs.py:357-363
# asked: {"lines": [363], "branches": []}
# gained: {"lines": [363], "branches": []}

import pytest
from semantic_release.hvcs import Gitlab

@pytest.fixture
def mock_domain(monkeypatch):
    monkeypatch.setattr(Gitlab, 'domain', lambda: 'example.com')

def test_api_url(mock_domain):
    expected_url = "https://example.com"
    assert Gitlab.api_url() == expected_url
