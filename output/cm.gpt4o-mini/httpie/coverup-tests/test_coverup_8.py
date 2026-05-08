# file: httpie/client.py:223-240
# asked: {"lines": [223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 240], "branches": [[225, 226], [225, 229], [227, 228], [227, 229]]}
# gained: {"lines": [223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 240], "branches": [[225, 226], [225, 229], [227, 228], [227, 229]]}

import pytest
import argparse
from httpie.client import make_send_kwargs_mergeable_from_env

@pytest.fixture
def args_with_cert():
    return argparse.Namespace(cert='path/to/cert.pem', cert_key='path/to/key.pem', proxy=[], verify='yes')

@pytest.fixture
def args_with_cert_only():
    return argparse.Namespace(cert='path/to/cert.pem', cert_key=None, proxy=[], verify='yes')

@pytest.fixture
def args_with_no_cert():
    return argparse.Namespace(cert=None, cert_key=None, proxy=[], verify='yes')

@pytest.fixture
def args_with_invalid_verify():
    return argparse.Namespace(cert=None, cert_key=None, proxy=[], verify='invalid')

def test_make_send_kwargs_mergeable_from_env_with_cert_and_key(args_with_cert):
    result = make_send_kwargs_mergeable_from_env(args_with_cert)
    assert result['cert'] == ('path/to/cert.pem', 'path/to/key.pem')
    assert result['stream'] is True
    assert result['verify'] is True
    assert result['proxies'] == {}

def test_make_send_kwargs_mergeable_from_env_with_cert_only(args_with_cert_only):
    result = make_send_kwargs_mergeable_from_env(args_with_cert_only)
    assert result['cert'] == 'path/to/cert.pem'
    assert result['stream'] is True
    assert result['verify'] is True
    assert result['proxies'] == {}

def test_make_send_kwargs_mergeable_from_env_with_no_cert(args_with_no_cert):
    result = make_send_kwargs_mergeable_from_env(args_with_no_cert)
    assert result['cert'] is None
    assert result['stream'] is True
    assert result['verify'] is True
    assert result['proxies'] == {}

def test_make_send_kwargs_mergeable_from_env_with_invalid_verify(args_with_invalid_verify):
    result = make_send_kwargs_mergeable_from_env(args_with_invalid_verify)
    assert result['cert'] is None
    assert result['stream'] is True
    assert result['verify'] == 'invalid'
    assert result['proxies'] == {}
