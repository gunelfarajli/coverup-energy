# file: py_backwards/compiler.py:15-51
# asked: {"lines": [24, 25, 47, 48, 49], "branches": [[23, 24]]}
# gained: {"lines": [24, 25], "branches": [[23, 24]]}

import pytest
from py_backwards.compiler import _transform
from py_backwards.types import CompilationTarget
from py_backwards.exceptions import TransformationError
from unittest.mock import MagicMock

# Mock transformer for testing
class MockTransformer:
    def __init__(self, target, transform_result):
        self.target = target
        self.transform_result = transform_result

    def transform(self, tree):
        return self.transform_result

# Test cases to cover missing lines
def test_transform_skip_transformer(monkeypatch):
    # Arrange
    mock_transformer = MockTransformer(target=(2, 7), transform_result=MagicMock(tree_changed=False))
    monkeypatch.setattr('py_backwards.compiler.transformers', [mock_transformer])
    
    # Act
    result_code, dependencies = _transform("test_path", "print('Hello, World!')", (3, 6))
    
    # Assert
    assert result_code.strip() == "print('Hello, World!')"
    assert dependencies == []

def test_transform_exception_handling(monkeypatch):
    # Arrange
    mock_transformer = MockTransformer(target=(3, 6), transform_result=MagicMock(tree_changed=True))
    monkeypatch.setattr('py_backwards.compiler.transformers', [mock_transformer])
    
    # Simulate an exception in the transform method
    def raise_exception(tree):
        raise Exception("Transformation failed")
    
    mock_transformer.transform = raise_exception
    
    # Act & Assert
    with pytest.raises(TransformationError) as exc_info:
        _transform("test_path", "print('Hello, World!')", (3, 6))
    
    assert exc_info.value.filename == "test_path"
    assert exc_info.value.transformer == mock_transformer
    assert "Transformation failed" in str(exc_info.value.traceback)
