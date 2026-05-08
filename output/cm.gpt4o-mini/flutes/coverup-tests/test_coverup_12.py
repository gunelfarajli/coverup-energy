# file: flutes/timing.py:9-34
# asked: {"lines": [9, 10, 30, 31, 32, 33, 34], "branches": []}
# gained: {"lines": [9, 10, 30, 31, 32, 33, 34], "branches": []}

import pytest
import time
from flutes.timing import work_in_progress

def test_work_in_progress(monkeypatch):
    # Mocking print to capture output
    output = []
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: output.append(' '.join(map(str, args))))

    # Test the context manager
    with work_in_progress("Testing work in progress"):
        time.sleep(0.1)  # Simulate work being done

    # Check that the output contains the expected strings
    assert "Testing work in progress... " in output[0]
    assert "done." in output[1]  # Check for the second print statement
    assert len(output) == 2  # Ensure two print statements were called
    assert "done. (" in output[1]  # Check for time output
