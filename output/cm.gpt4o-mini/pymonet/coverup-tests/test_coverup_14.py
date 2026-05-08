# file: pymonet/task.py:38-54
# asked: {"lines": [38, 48, 49, 50, 51, 54], "branches": []}
# gained: {"lines": [38, 48, 49, 50, 51, 54], "branches": []}

import pytest
from pymonet.task import Task

class MockTask(Task):
    def __init__(self, fn):
        self.fn = fn

    def fork(self, reject, resolve):
        # Simulate a successful resolution
        try:
            resolve(self.fn("test_value"))
        except Exception as e:
            reject(e)

def test_map_success(monkeypatch):
    # Arrange
    def mock_fn(value):
        return value.upper()

    task = MockTask(lambda x: x)  # Initial task that just returns the input
    mapped_task = task.map(mock_fn)

    # Act
    result = None
    def resolve(value):
        nonlocal result
        result = value

    mapped_task.fork(lambda x: None, resolve)

    # Assert
    assert result == "TEST_VALUE"

def test_map_reject(monkeypatch):
    # Arrange
    def mock_fn(value):
        raise ValueError("Error in mapping")

    task = MockTask(lambda x: x)  # Initial task that just returns the input
    mapped_task = task.map(mock_fn)

    # Act
    error_result = None
    def reject(value):
        nonlocal error_result
        error_result = value

    mapped_task.fork(reject, lambda x: None)

    # Assert
    assert isinstance(error_result, ValueError)  # Ensure reject is called with ValueError
    assert str(error_result) == "Error in mapping"
