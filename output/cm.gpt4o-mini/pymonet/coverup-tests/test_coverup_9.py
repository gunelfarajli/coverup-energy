# file: pymonet/task.py:26-36
# asked: {"lines": [26, 27, 36], "branches": []}
# gained: {"lines": [26, 27, 36], "branches": []}

import pytest
from pymonet.task import Task

class TestTask:
    def test_reject(self):
        def mock_reject(value):
            assert value == "test_value"

        task = Task.reject("test_value")
        task.fork(mock_reject, None)

    def test_reject_with_different_value(self):
        def mock_reject(value):
            assert value == 42

        task = Task.reject(42)
        task.fork(mock_reject, None)
