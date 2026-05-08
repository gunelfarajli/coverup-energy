# file: semantic_release/ci_checks.py:91-100
# asked: {"lines": [99, 100], "branches": []}
# gained: {"lines": [99, 100], "branches": []}

import os
import pytest
from semantic_release.ci_checks import bitbucket
from semantic_release.errors import CiVerificationError

@pytest.fixture(autouse=True)
def set_env_vars(monkeypatch):
    monkeypatch.setenv("BITBUCKET_BRANCH", "test-branch")
    monkeypatch.setenv("BITBUCKET_PR_ID", "")

def test_bitbucket_branch_check():
    bitbucket("test-branch")  # This should pass as the branch matches

def test_bitbucket_pr_id_check(monkeypatch):
    monkeypatch.setenv("BITBUCKET_PR_ID", "12345")  # Set PR ID to a non-empty value
    with pytest.raises(CiVerificationError):
        bitbucket("test-branch")  # This should raise an error due to PR ID being set
