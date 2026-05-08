# file: py_backwards/compiler.py:54-74
# asked: {"lines": [54, 56, 57, 59, 60, 61, 62, 63, 64, 66, 67, 68, 69, 71, 72, 74], "branches": []}
# gained: {"lines": [54, 56, 57, 59, 60, 61, 62, 63, 64, 66, 67, 71, 72, 74], "branches": []}

import pytest
from unittest.mock import MagicMock, mock_open, patch
from py_backwards.files import InputOutput
from py_backwards.types import CompilationTarget
from py_backwards.exceptions import CompilationError
from py_backwards.compiler import _compile_file

@pytest.fixture
def mock_paths():
    input_mock = MagicMock()
    output_mock = MagicMock()
    input_mock.open = mock_open(read_data='print("Hello, World!")')
    output_mock.open = mock_open()
    output_mock.parent.mkdir = MagicMock()
    return InputOutput(input=input_mock, output=output_mock)

@pytest.fixture
def mock_target():
    return (3, 8)  # Example values for the CompilationTarget tuple

def test_compile_file_success(mock_paths, mock_target):
    with patch('py_backwards.compiler._transform') as mock_transform:
        mock_transform.return_value = ('transformed_code', ['dependency1', 'dependency2'])
        dependencies = _compile_file(mock_paths, mock_target)

        mock_paths.output.parent.mkdir.assert_called_once_with(parents=True)
        mock_paths.output.open().write.assert_called_once_with('transformed_code')
        assert dependencies == ['dependency1', 'dependency2']

def test_compile_file_syntax_error(mock_paths, mock_target):
    with patch('py_backwards.compiler._transform', side_effect=SyntaxError('Invalid syntax', ('<string>', 1, 0, ''))) as mock_transform:
        mock_paths.input.as_posix.return_value = '<string>'
        with pytest.raises(CompilationError) as excinfo:
            _compile_file(mock_paths, mock_target)
        
        assert excinfo.value.filename == '<string>'
        assert excinfo.value.code == 'print("Hello, World!")'
        assert excinfo.value.lineno == 1
        assert excinfo.value.offset == 0
        assert mock_paths.output.parent.mkdir.call_count == 0
        mock_paths.output.open().write.assert_not_called()
