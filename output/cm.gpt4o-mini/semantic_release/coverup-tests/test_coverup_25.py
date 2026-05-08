# file: semantic_release/ci_checks.py:55-64
# asked: {"lines": [63, 64], "branches": []}
# gained: {"lines": [63, 64], "branches": []}

import os
import pytest

from semantic_release.ci_checks import frigg

@pytest.fixture(autouse=True)
def cleanup(monkeypatch):
    yield
    monkeypatch.undo()

def test_frigg_correct_branch(monkeypatch):
    monkeypatch.setenv("FRIGG_BUILD_BRANCH", "main")
    monkeypatch.setenv("FRIGG_PULL_REQUEST", "")
    frigg("main")  # This should pass without assertion errors

def test_frigg_incorrect_branch(monkeypatch):
    monkeypatch.setenv("FRIGG_BUILD_BRANCH", "develop")
    monkeypatch.setenv("FRIGG_PULL_REQUEST", "")
    with pytest.raises(Exception) as excinfo:
        frigg("main")  # This should raise an exception
    assert "The verification check for the environment did not pass." in str(excinfo.value)

def test_frigg_pull_request(monkeypatch):
    monkeypatch.setenv("FRIGG_BUILD_BRANCH", "main")
    monkeypatch.setenv("FRIGG_PULL_REQUEST", "1")
    with pytest.raises(Exception) as excinfo:
        frigg("main")  # This should raise an exception
    assert "The verification check for the environment did not pass." in str(excinfo.value)
