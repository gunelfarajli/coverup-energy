# file: docstring_parser/common.py:24-42
# asked: {"lines": [24, 25, 33, 41, 42], "branches": []}
# gained: {"lines": [24, 25, 33, 41, 42], "branches": []}

import pytest
from docstring_parser.common import DocstringMeta

def test_docstring_meta_initialization_with_empty_args():
    """Test initialization of DocstringMeta with empty args."""
    meta = DocstringMeta([], "This is a description.")
    assert meta.args == []
    assert meta.description == "This is a description."

def test_docstring_meta_initialization_with_single_arg():
    """Test initialization of DocstringMeta with a single argument."""
    meta = DocstringMeta(["arg1"], "This is a description.")
    assert meta.args == ["arg1"]
    assert meta.description == "This is a description."

def test_docstring_meta_initialization_with_multiple_args():
    """Test initialization of DocstringMeta with multiple arguments."""
    meta = DocstringMeta(["arg1", "arg2", "arg3"], "This is a description.")
    assert meta.args == ["arg1", "arg2", "arg3"]
    assert meta.description == "This is a description."

def test_docstring_meta_initialization_with_none_description():
    """Test initialization of DocstringMeta with None as description."""
    meta = DocstringMeta(["arg1"], None)
    assert meta.args == ["arg1"]
    assert meta.description is None
