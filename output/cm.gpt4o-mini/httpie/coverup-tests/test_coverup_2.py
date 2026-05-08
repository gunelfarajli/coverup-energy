# file: httpie/plugins/base.py:115-148
# asked: {"lines": [115, 116, 120, 122, 129, 130, 131, 133, 139, 141, 148], "branches": []}
# gained: {"lines": [115, 116, 120, 122, 129, 130, 131, 133, 139, 141, 148], "branches": []}

import pytest
from httpie.plugins.base import FormatterPlugin

@pytest.fixture
def formatter_plugin():
    return FormatterPlugin(format_options={})

def test_formatter_plugin_init(formatter_plugin):
    assert formatter_plugin.enabled is True
    assert formatter_plugin.kwargs == {'format_options': {}}
    assert 'format_options' in formatter_plugin.kwargs

def test_format_headers(formatter_plugin):
    headers = "Content-Type: application/json\nContent-Length: 123"
    formatted_headers = formatter_plugin.format_headers(headers)
    assert formatted_headers == headers  # Ensure it returns the same headers

def test_format_body(formatter_plugin):
    content = '{"key": "value"}'
    mime = 'application/json'
    formatted_content = formatter_plugin.format_body(content, mime)
    assert formatted_content == content  # Ensure it returns the same content
