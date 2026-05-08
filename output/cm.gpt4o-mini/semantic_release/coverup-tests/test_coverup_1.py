# file: semantic_release/ci_checks.py:30-39
# asked: {"lines": [30, 31, 38, 39], "branches": []}
# gained: {"lines": [30, 31, 38, 39], "branches": []}

import os
import pytest
from semantic_release.ci_checks import travis
from semantic_release.errors import CiVerificationError

@pytest.fixture
def set_env_vars(monkeypatch):
    monkeypatch.setenv("TRAVIS_BRANCH", "main")
    monkeypatch.setenv("TRAVIS_PULL_REQUEST", "false")

def test_travis_success(set_env_vars):
    assert travis("main") is True

def test_travis_failure_branch(set_env_vars):
    with pytest.raises(CiVerificationError):
        travis("develop")

def test_travis_failure_pull_request(set_env_vars):
    with pytest.raises(CiVerificationError):
        os.environ["TRAVIS_PULL_REQUEST"] = "true"
        travis("main")
