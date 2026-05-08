# file: docstring_parser/common.py:45-62
# asked: {"lines": [45, 46, 48, 58, 59, 60, 61, 62], "branches": []}
# gained: {"lines": [45, 46, 48, 58, 59, 60, 61, 62], "branches": []}

import pytest
from docstring_parser.common import DocstringParam

@pytest.fixture
def docstring_param_data():
    return {
        "args": ["arg1", "arg2"],
        "description": "This is a test parameter.",
        "arg_name": "test_param",
        "type_name": "str",
        "is_optional": False,
        "default": None
    }

def test_docstring_param_initialization(docstring_param_data):
    param = DocstringParam(
        args=docstring_param_data["args"],
        description=docstring_param_data["description"],
        arg_name=docstring_param_data["arg_name"],
        type_name=docstring_param_data["type_name"],
        is_optional=docstring_param_data["is_optional"],
        default=docstring_param_data["default"]
    )
    
    assert param.arg_name == docstring_param_data["arg_name"]
    assert param.type_name == docstring_param_data["type_name"]
    assert param.is_optional == docstring_param_data["is_optional"]
    assert param.default == docstring_param_data["default"]

def test_docstring_param_with_optional_and_default():
    param = DocstringParam(
        args=["arg1"],
        description="An optional parameter.",
        arg_name="optional_param",
        type_name="int",
        is_optional=True,
        default="10"
    )
    
    assert param.arg_name == "optional_param"
    assert param.type_name == "int"
    assert param.is_optional is True
    assert param.default == "10"
