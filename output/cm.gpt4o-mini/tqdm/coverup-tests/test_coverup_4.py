# file: tqdm/contrib/logging.py:48-98
# asked: {"lines": [82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 97, 98], "branches": [[82, 83], [82, 84], [86, 87], [86, 95], [89, 90], [89, 92], [97, 0], [97, 98]]}
# gained: {"lines": [82, 83, 84, 85, 86, 87, 88, 89, 92, 93, 94, 95, 97, 98], "branches": [[82, 83], [82, 84], [86, 87], [86, 95], [89, 92], [97, 0], [97, 98]]}

import logging
import pytest
from tqdm import trange
from tqdm.contrib.logging import logging_redirect_tqdm

@pytest.fixture
def setup_logging(monkeypatch):
    logger = logging.getLogger("test_logger")
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    logger.addHandler(handler)
    yield logger
    logger.removeHandler(handler)

def test_logging_redirect_tqdm_no_loggers(setup_logging, capsys):
    with logging_redirect_tqdm():
        logger = setup_logging
        logger.info("This is a test log message.")
    
    captured = capsys.readouterr()
    assert "This is a test log message." in captured.err

def test_logging_redirect_tqdm_with_loggers(setup_logging, capsys):
    logger = setup_logging
    with logging_redirect_tqdm(loggers=[logger]):
        for i in trange(3):
            logger.info(f"Logging iteration {i}")
    
    captured = capsys.readouterr()
    assert "Logging iteration 0" in captured.err
    assert "Logging iteration 1" in captured.err
    assert "Logging iteration 2" in captured.err
