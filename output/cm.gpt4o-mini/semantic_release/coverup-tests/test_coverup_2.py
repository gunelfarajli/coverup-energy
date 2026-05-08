# file: semantic_release/ci_checks.py:79-87
# asked: {"lines": [79, 80, 87], "branches": []}
# gained: {"lines": [79, 80, 87], "branches": []}

import os
import pytest
from semantic_release.ci_checks import gitlab
from semantic_release.errors import CiVerificationError

@pytest.fixture
def set_env_var(monkeypatch):
    def _set_env_var(branch):
        monkeypatch.setenv("CI_COMMIT_REF_NAME", branch)
    return _set_env_var

def test_gitlab_success(set_env_var):
    set_env_var("main")
    assert gitlab("main") is True

def test_gitlab_failure(set_env_var):
    set_env_var("develop")
    with pytest.raises(CiVerificationError, match='The verification check for the environment did not pass.'):
        gitlab("main")
