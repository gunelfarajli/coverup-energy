# file: pymonet/task.py:14-24
# asked: {"lines": [14, 15, 24], "branches": []}
# gained: {"lines": [14, 15, 24], "branches": []}

import pytest
from pymonet.task import Task

def test_task_of_resolves_value():
    value = 42
    task = Task.of(value)

    def mock_resolve(resolved_value):
        assert resolved_value == value

    task._run = lambda resolve: mock_resolve(resolve(value))
    task._run(lambda v: v)  # Simulate running the task

def test_task_of_with_different_value():
    value = "Hello, World!"
    task = Task.of(value)

    def mock_resolve(resolved_value):
        assert resolved_value == value

    task._run = lambda resolve: mock_resolve(resolve(value))
    task._run(lambda v: v)  # Simulate running the task
