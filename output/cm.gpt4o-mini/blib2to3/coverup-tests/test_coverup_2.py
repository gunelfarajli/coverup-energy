# file: src/blib2to3/pytree.py:396-419
# asked: {"lines": [396, 400, 401, 402, 411, 412, 413, 414, 415, 416, 417, 418, 419], "branches": [[412, 413], [412, 414], [416, 417], [416, 418]]}
# gained: {"lines": [396, 400, 401, 402, 411, 412, 413, 414, 415, 416, 417, 418, 419], "branches": [[412, 413], [412, 414], [416, 417], [416, 418]]}

import pytest
from blib2to3.pytree import Leaf

@pytest.fixture
def mock_context(monkeypatch):
    # Mocking a context to test the context-related logic
    mock_context = ("prefix", (1, 2))
    return mock_context

def test_leaf_initialization_with_valid_type_and_value():
    leaf = Leaf(type=100, value="test")
    assert leaf.type == 100
    assert leaf.value == "test"
    assert leaf.children == []
    assert leaf.fixers_applied == []

def test_leaf_initialization_with_context(mock_context):
    leaf = Leaf(type=100, value="test", context=mock_context)
    assert leaf._prefix == "prefix"
    assert leaf.lineno == 1
    assert leaf.column == 2

def test_leaf_initialization_with_prefix():
    leaf = Leaf(type=100, value="test", prefix="custom_prefix")
    assert leaf._prefix == "custom_prefix"

def test_leaf_initialization_with_fixers_applied():
    leaf = Leaf(type=100, value="test", fixers_applied=["fixer1", "fixer2"])
    assert leaf.fixers_applied == ["fixer1", "fixer2"]

def test_leaf_initialization_invalid_type():
    with pytest.raises(AssertionError):
        Leaf(type=256, value="test")  # Type out of range
