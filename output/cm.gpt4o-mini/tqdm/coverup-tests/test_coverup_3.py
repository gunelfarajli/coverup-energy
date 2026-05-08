# file: tqdm/contrib/logging.py:42-45
# asked: {"lines": [42, 43, 44, 45], "branches": [[43, 0], [43, 44], [44, 43], [44, 45]]}
# gained: {"lines": [42, 43, 44, 45], "branches": [[43, 0], [43, 44], [44, 43], [44, 45]]}

import logging
import sys
import pytest
from tqdm.contrib.logging import _get_first_found_console_logging_handler

@pytest.fixture
def setup_handlers():
    # Create a mock StreamHandler for stdout and stderr
    stdout_handler = logging.StreamHandler(sys.stdout)
    stderr_handler = logging.StreamHandler(sys.stderr)
    other_handler = logging.FileHandler('test.log')

    # Return a list of handlers including one console handler
    return [other_handler, stdout_handler, stderr_handler]

def test_get_first_found_console_logging_handler_with_stdout(setup_handlers):
    handlers = setup_handlers
    result = _get_first_found_console_logging_handler(handlers)
    assert result is not None
    assert isinstance(result, logging.StreamHandler)
    assert result.stream is sys.stdout

def test_get_first_found_console_logging_handler_with_stderr(setup_handlers):
    handlers = setup_handlers
    # Remove stdout handler to test stderr
    handlers.remove(handlers[1])  # Remove stdout handler
    result = _get_first_found_console_logging_handler(handlers)
    assert result is not None
    assert isinstance(result, logging.StreamHandler)
    assert result.stream is sys.stderr

def test_get_first_found_console_logging_handler_no_console_handler():
    handlers = [logging.FileHandler('test.log')]
    result = _get_first_found_console_logging_handler(handlers)
    assert result is None
