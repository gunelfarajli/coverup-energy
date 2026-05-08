# file: httpie/plugins/base.py:56-67
# asked: {"lines": [56, 67], "branches": []}
# gained: {"lines": [56, 67], "branches": []}

import pytest
from httpie.plugins.base import AuthPlugin

class TestAuthPlugin(AuthPlugin):
    def get_auth(self, username=None, password=None):
        if username and password:
            return f"Auth for {username} with password {password}"
        return None

def test_get_auth_with_credentials(monkeypatch):
    plugin = TestAuthPlugin()
    monkeypatch.setattr(plugin, 'raw_auth', 'user:pass')
    
    result = plugin.get_auth(username='user', password='pass')
    assert result == "Auth for user with password pass"

def test_get_auth_without_credentials():
    plugin = TestAuthPlugin()
    
    result = plugin.get_auth()
    assert result is None

def test_get_auth_not_implemented():
    plugin = AuthPlugin()
    with pytest.raises(NotImplementedError):
        plugin.get_auth(username='user', password='pass')
