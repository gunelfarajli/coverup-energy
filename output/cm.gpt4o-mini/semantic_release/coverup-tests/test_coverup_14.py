# file: semantic_release/hvcs.py:365-371
# asked: {"lines": [371], "branches": []}
# gained: {"lines": [371], "branches": []}

import os
import pytest
from semantic_release.hvcs import Gitlab

def test_gitlab_token_with_env_var(monkeypatch):
    # Arrange
    monkeypatch.setenv("GL_TOKEN", "test_token_value")

    # Act
    token = Gitlab.token()

    # Assert
    assert token == "test_token_value"

def test_gitlab_token_without_env_var(monkeypatch):
    # Arrange
    monkeypatch.delenv("GL_TOKEN", raising=False)

    # Act
    token = Gitlab.token()

    # Assert
    assert token is None
