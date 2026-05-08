# file: docstring_parser/common.py:65-80
# asked: {"lines": [65, 66, 68, 74, 77, 78, 79, 80], "branches": []}
# gained: {"lines": [65, 66, 68, 74, 77, 78, 79, 80], "branches": []}

import pytest
from docstring_parser.common import DocstringReturns

@pytest.fixture
def docstring_returns():
    """Fixture to create a DocstringReturns instance."""
    return DocstringReturns(
        args=['arg1', 'arg2'],
        description='This is a test description.',
        type_name='int',
        is_generator=False,
        return_name='result'
    )

def test_docstring_returns_initialization(docstring_returns):
    """Test the initialization of DocstringReturns."""
    assert docstring_returns.args == ['arg1', 'arg2']
    assert docstring_returns.description == 'This is a test description.'
    assert docstring_returns.type_name == 'int'
    assert docstring_returns.is_generator is False
    assert docstring_returns.return_name == 'result'

def test_docstring_returns_with_optional_return_name():
    """Test DocstringReturns with default return_name."""
    instance = DocstringReturns(
        args=['arg1'],
        description='Another description.',
        type_name='str',
        is_generator=True
    )
    assert instance.return_name is None
    assert instance.is_generator is True
