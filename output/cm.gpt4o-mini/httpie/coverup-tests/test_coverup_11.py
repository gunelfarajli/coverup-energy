# file: httpie/client.py:176-178
# asked: {"lines": [177, 178], "branches": []}
# gained: {"lines": [177, 178], "branches": []}

import sys
import pytest
from httpie.utils import repr_dict
from httpie.client import dump_request

def test_dump_request(monkeypatch, capsys):
    # Prepare the kwargs to be passed
    kwargs = {'method': 'GET', 'url': 'http://example.com', 'headers': {'Accept': 'application/json'}}

    # Call the function
    dump_request(kwargs)

    # Capture the output
    captured = capsys.readouterr()

    # Check if the output is as expected
    expected_output = f'\n>>> requests.request(**{repr_dict(kwargs)})\n\n'
    assert captured.err == expected_output
