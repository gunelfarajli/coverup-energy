# file: semantic_release/ci_checks.py:103-115
# asked: {"lines": [103, 104, 112, 113, 114, 115], "branches": []}
# gained: {"lines": [103, 104, 112, 113, 114, 115], "branches": []}

import os
import pytest
from semantic_release.ci_checks import jenkins
from semantic_release.errors import CiVerificationError

@pytest.fixture(autouse=True)
def setup_environment(monkeypatch):
    monkeypatch.setenv("JENKINS_URL", "http://example.com")
    monkeypatch.setenv("BRANCH_NAME", "main")
    monkeypatch.setenv("GIT_BRANCH", "main")
    monkeypatch.setenv("CHANGE_ID", "")

def test_jenkins_success(setup_environment):
    assert jenkins("main") is True

def test_jenkins_branch_name_mismatch(monkeypatch):
    monkeypatch.setenv("BRANCH_NAME", "feature")
    with pytest.raises(CiVerificationError, match='The verification check for the environment did not pass.'):
        jenkins("main")

def test_jenkins_missing_jenkins_url(monkeypatch):
    monkeypatch.delenv("JENKINS_URL", raising=False)
    with pytest.raises(CiVerificationError, match='The verification check for the environment did not pass.'):
        jenkins("main")

def test_jenkins_pull_request_id_present(monkeypatch):
    monkeypatch.setenv("CHANGE_ID", "12345")
    with pytest.raises(CiVerificationError, match='The verification check for the environment did not pass.'):
        jenkins("main")
