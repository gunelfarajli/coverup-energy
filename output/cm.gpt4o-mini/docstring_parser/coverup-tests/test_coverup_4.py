# file: docstring_parser/common.py:98-110
# asked: {"lines": [98, 99, 101, 108, 109, 110], "branches": []}
# gained: {"lines": [98, 99, 101, 108, 109, 110], "branches": []}

import pytest
from docstring_parser.common import DocstringDeprecated

@pytest.fixture
def setup_deprecated_docstring(monkeypatch):
    # Mocking any necessary dependencies or state
    pass

def test_docstring_deprecated_initialization(setup_deprecated_docstring):
    args = ["arg1", "arg2"]
    description = "This is a deprecated function."
    version = "1.0.0"
    
    deprecated_docstring = DocstringDeprecated(args, description, version)
    
    assert deprecated_docstring.args == args
    assert deprecated_docstring.description == description
    assert deprecated_docstring.version == version

def test_docstring_deprecated_initialization_no_description(setup_deprecated_docstring):
    args = ["arg1", "arg2"]
    version = "1.0.0"
    
    deprecated_docstring = DocstringDeprecated(args, None, version)
    
    assert deprecated_docstring.args == args
    assert deprecated_docstring.description is None
    assert deprecated_docstring.version == version

def test_docstring_deprecated_initialization_no_version(setup_deprecated_docstring):
    args = ["arg1", "arg2"]
    description = "This is a deprecated function."
    
    deprecated_docstring = DocstringDeprecated(args, description, None)
    
    assert deprecated_docstring.args == args
    assert deprecated_docstring.description == description
    assert deprecated_docstring.version is None
