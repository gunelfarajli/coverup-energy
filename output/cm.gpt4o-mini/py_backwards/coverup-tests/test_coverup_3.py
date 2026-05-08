# file: py_backwards/compiler.py:15-51
# asked: {"lines": [15, 17, 18, 19, 20, 22, 23, 24, 25, 27, 29, 30, 31, 32, 33, 34, 36, 37, 38, 40, 41, 42, 44, 45, 46, 47, 48, 49, 51], "branches": [[22, 23], [22, 51], [23, 24], [23, 27], [36, 37], [36, 40]]}
# gained: {"lines": [15, 17, 18, 19, 20, 22, 23, 27, 29, 30, 31, 32, 33, 34, 36, 37, 38, 40, 41, 42, 44, 45, 46, 51], "branches": [[22, 23], [22, 51], [23, 27], [36, 37], [36, 40]]}

import pytest
from unittest.mock import MagicMock
from py_backwards.types import CompilationTarget
from py_backwards.exceptions import TransformationError
from py_backwards.compiler import _transform

@pytest.fixture
def mock_transformer(mocker):
    transformer = MagicMock()
    transformer.target = (2, 0)  # Use a tuple to represent the target version
    transformer.transform.return_value = MagicMock(tree_changed=True, dependencies=['dep1', 'dep2'])
    return transformer

@pytest.fixture
def setup_transformers(mocker, mock_transformer):
    mocker.patch('py_backwards.compiler.transformers', [mock_transformer])
    return [mock_transformer]  # Return the list of transformers for use in tests

def test_transform_with_transformer_changes(setup_transformers):
    path = 'test.py'
    code = 'print("Hello, World!")'
    target = (2, 0)  # Use a tuple to represent the target version

    result_code, dependencies = _transform(path, code, target)

    assert result_code is not None
    assert 'dep1' in dependencies
    assert 'dep2' in dependencies

def test_transform_with_no_transformer_changes(setup_transformers):
    path = 'test.py'
    code = 'print("Hello, World!")'
    target = (2, 0)  # Use a tuple to represent the target version

    setup_transformers[0].transform.return_value = MagicMock(tree_changed=False)

    result_code, dependencies = _transform(path, code, target)

    assert result_code is not None
    assert dependencies == []

def test_transformer_raises_transformation_error(setup_transformers):
    path = 'test.py'
    code = 'print("Hello, World!")'
    target = (2, 0)  # Use a tuple to represent the target version

    setup_transformers[0].transform.side_effect = Exception("Transformation failed")

    with pytest.raises(TransformationError):
        _transform(path, code, target)

def test_transform_with_unparse_error(setup_transformers):
    path = 'test.py'
    code = 'print("Hello, World!")'
    target = (2, 0)  # Use a tuple to represent the target version

    setup_transformers[0].transform.return_value = MagicMock(tree_changed=True, dependencies=['dep1'])
    setup_transformers[0].transform.side_effect = Exception("Unparse failed")

    with pytest.raises(TransformationError):
        _transform(path, code, target)
