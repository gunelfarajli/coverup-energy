# file: httpie/plugins/base.py:70-91
# asked: {"lines": [91], "branches": []}
# gained: {"lines": [91], "branches": []}

import pytest
from httpie.plugins.base import TransportPlugin

class TestTransportPlugin(TransportPlugin):
    def get_adapter(self):
        return "Mocked Adapter"

def test_get_adapter_not_implemented():
    plugin = TransportPlugin()
    with pytest.raises(NotImplementedError):
        plugin.get_adapter()

def test_get_adapter_implemented():
    plugin = TestTransportPlugin()
    adapter = plugin.get_adapter()
    assert adapter == "Mocked Adapter"
