# file: tqdm/contrib/logging.py:101-128
# asked: {"lines": [123, 124, 125, 126, 127, 128], "branches": []}
# gained: {"lines": [123, 124, 125, 126, 127, 128], "branches": []}

import pytest
from unittest.mock import MagicMock
from tqdm.contrib.logging import tqdm_logging_redirect

@pytest.fixture
def mock_logging_redirect_tqdm(mocker):
    return mocker.patch('tqdm.contrib.logging.logging_redirect_tqdm', return_value=MagicMock())

def test_tqdm_logging_redirect_with_loggers(mock_logging_redirect_tqdm):
    loggers = [MagicMock()]
    with tqdm_logging_redirect(loggers=loggers) as pbar:
        assert pbar is not None
        assert hasattr(pbar, 'update')  # Check if pbar has the update method

def test_tqdm_logging_redirect_with_custom_tqdm_class(mock_logging_redirect_tqdm):
    class CustomTqdm:
        def __enter__(self):
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            pass

    with tqdm_logging_redirect(tqdm_class=CustomTqdm) as pbar:
        assert pbar is not None
        assert isinstance(pbar, CustomTqdm)

def test_tqdm_logging_redirect_with_args_kwargs(mock_logging_redirect_tqdm):
    with tqdm_logging_redirect(total=10, desc='Processing') as pbar:
        assert pbar is not None
        assert pbar.total == 10
        assert pbar.desc == 'Processing'
