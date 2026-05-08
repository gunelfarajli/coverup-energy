# file: httpie/client.py:215-220
# asked: {"lines": [215, 216, 217, 218, 220], "branches": []}
# gained: {"lines": [215, 216, 217, 218, 220], "branches": []}

import pytest
import argparse
from httpie.client import make_send_kwargs

@pytest.fixture
def args_with_timeout():
    return argparse.Namespace(timeout=5)

@pytest.fixture
def args_without_timeout():
    return argparse.Namespace(timeout=None)

def test_make_send_kwargs_with_timeout(args_with_timeout):
    result = make_send_kwargs(args_with_timeout)
    assert result == {'timeout': 5, 'allow_redirects': False}

def test_make_send_kwargs_without_timeout(args_without_timeout):
    result = make_send_kwargs(args_without_timeout)
    assert result == {'timeout': None, 'allow_redirects': False}
