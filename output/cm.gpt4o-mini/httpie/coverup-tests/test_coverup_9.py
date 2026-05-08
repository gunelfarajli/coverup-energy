# file: httpie/client.py:147-173
# asked: {"lines": [147, 149, 150, 152, 155, 156, 157, 159, 160, 163, 166, 167, 168, 169, 170, 173], "branches": [[166, 167], [166, 173]]}
# gained: {"lines": [147, 149, 150, 152, 155, 156, 157, 159, 160, 163, 166, 167, 168, 169, 170, 173], "branches": [[166, 167], [166, 173]]}

import pytest
import requests
from httpie.client import build_requests_session
from httpie.ssl import HTTPieHTTPSAdapter, AVAILABLE_SSL_VERSION_ARG_MAPPING

@pytest.fixture
def mock_plugin_manager(mocker):
    mock_plugins = mocker.patch('httpie.plugins.registry.plugin_manager.get_transport_plugins')
    mock_plugins.return_value = [MockTransportPlugin]
    return mock_plugins

class MockTransportPlugin:
    prefix = 'mock_prefix'
    
    @staticmethod
    def get_adapter():
        return HTTPieHTTPSAdapter(verify=True)

def test_build_requests_session_with_ssl_version(mock_plugin_manager):
    # Use a valid key from the AVAILABLE_SSL_VERSION_ARG_MAPPING
    valid_ssl_version = next(iter(AVAILABLE_SSL_VERSION_ARG_MAPPING.keys()))
    session = build_requests_session(verify=True, ssl_version=valid_ssl_version, ciphers='HIGH')
    
    assert isinstance(session, requests.Session)
    assert len(session.adapters) > 0
    assert 'https://' in session.adapters

def test_build_requests_session_without_ssl_version(mock_plugin_manager):
    session = build_requests_session(verify=False)
    
    assert isinstance(session, requests.Session)
    assert len(session.adapters) > 0
    assert 'https://' in session.adapters

def test_build_requests_session_with_mock_plugin(mock_plugin_manager):
    session = build_requests_session(verify=True)
    
    assert isinstance(session, requests.Session)
    assert 'mock_prefix' in session.adapters
