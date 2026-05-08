# file: tqdm/gui.py:181-186
# asked: {"lines": [181, 186], "branches": []}
# gained: {"lines": [181, 186], "branches": []}

import pytest
from unittest.mock import patch
from tqdm.gui import tgrange

def test_tgrange_with_single_argument():
    with patch('tqdm.gui.tqdm_gui') as mock_tqdm_gui:
        result = tgrange(5)
        mock_tqdm_gui.assert_called_once()
        assert result is mock_tqdm_gui.return_value

def test_tgrange_with_multiple_arguments():
    with patch('tqdm.gui.tqdm_gui') as mock_tqdm_gui:
        result = tgrange(1, 10)
        mock_tqdm_gui.assert_called_once()
        assert result is mock_tqdm_gui.return_value

def test_tgrange_with_kwargs():
    with patch('tqdm.gui.tqdm_gui') as mock_tqdm_gui:
        result = tgrange(5, desc='Processing', total=5)
        mock_tqdm_gui.assert_called_once()
        assert result is mock_tqdm_gui.return_value
        assert mock_tqdm_gui.call_args[1]['desc'] == 'Processing'
        assert mock_tqdm_gui.call_args[1]['total'] == 5
