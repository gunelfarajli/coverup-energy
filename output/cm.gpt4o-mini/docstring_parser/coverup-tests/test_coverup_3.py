# file: docstring_parser/common.py:83-95
# asked: {"lines": [83, 84, 86, 93, 94, 95], "branches": []}
# gained: {"lines": [83, 84, 86, 93, 94, 95], "branches": []}

import pytest
from docstring_parser.common import DocstringRaises

@pytest.fixture
def docstring_raises():
    """Fixture to create a DocstringRaises instance."""
    return DocstringRaises(args=["ValueError"], description="An error occurred", type_name="ValueError")

def test_docstring_raises_initialization(docstring_raises):
    """Test initialization of DocstringRaises."""
    assert docstring_raises.args == ["ValueError"]
    assert docstring_raises.description == "An error occurred"
    assert docstring_raises.type_name == "ValueError"

def test_docstring_raises_empty_args():
    """Test DocstringRaises with empty args."""
    docstring_raises = DocstringRaises(args=[], description=None, type_name=None)
    assert docstring_raises.args == []
    assert docstring_raises.description is None
    assert docstring_raises.type_name is None

def test_docstring_raises_none_description():
    """Test DocstringRaises with None as description."""
    docstring_raises = DocstringRaises(args=["TypeError"], description=None, type_name="TypeError")
    assert docstring_raises.args == ["TypeError"]
    assert docstring_raises.description is None
    assert docstring_raises.type_name == "TypeError"
