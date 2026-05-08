# file: pymonet/task.py:56-72
# asked: {"lines": [56, 66, 67, 68, 69, 72], "branches": []}
# gained: {"lines": [56, 66, 67, 68, 69, 72], "branches": []}

import pytest
from pymonet.task import Task

class MockTask:
    def __init__(self, value):
        self.value = value

    def fork(self, reject, resolve):
        if self.value is None:
            reject("Rejected")
        else:
            resolve(self.value)

def test_bind_success():
    # Arrange
    task = Task(lambda reject, resolve: resolve(42))  # Create a Task that resolves to 42

    def mock_fn(value):
        return MockTask(value + 1)

    # Act
    bound_task = task.bind(mock_fn)
    results = []

    def mock_resolve(value):
        results.append(value)

    def mock_reject(value):
        results.append(value)

    bound_task.fork(mock_reject, mock_resolve)

    # Assert
    assert results == [43]  # 42 + 1 from mock_fn

def test_bind_reject():
    # Arrange
    task = Task(lambda reject, resolve: reject("Rejected"))  # Create a Task that immediately rejects

    def mock_fn(value):
        return MockTask(value + 1)

    # Act
    bound_task = task.bind(mock_fn)
    results = []

    def mock_resolve(value):
        results.append(value)

    def mock_reject(value):
        results.append(value)

    bound_task.fork(mock_reject, mock_resolve)

    # Assert
    assert results == ["Rejected"]  # Should reject with "Rejected"
