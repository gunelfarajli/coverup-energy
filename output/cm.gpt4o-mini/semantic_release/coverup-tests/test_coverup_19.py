# file: semantic_release/ci_checks.py:67-76
# asked: {"lines": [75, 76], "branches": []}
# gained: {"lines": [75, 76], "branches": []}

import os
import pytest
from semantic_release.ci_checks import circle
from semantic_release.errors import CiVerificationError

@pytest.fixture(autouse=True)
def setup_environment(monkeypatch):
    monkeypatch.setenv("CIRCLE_BRANCH", "test-branch")
    monkeypatch.setenv("CI_PULL_REQUEST", "")

def test_circle_success(setup_environment):
    circle("test-branch")  # This should pass without raising an error

def test_circle_failure_branch(setup_environment):
    with pytest.raises(CiVerificationError):
        circle("wrong-branch")  # This should raise an error due to branch mismatch

def test_circle_failure_pull_request(monkeypatch):
    monkeypatch.setenv("CI_PULL_REQUEST", "some_pull_request")
    with pytest.raises(CiVerificationError):
        circle("test-branch")  # This should raise an error due to pull request being set
