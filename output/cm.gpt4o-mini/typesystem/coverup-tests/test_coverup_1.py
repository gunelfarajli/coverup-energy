# file: typesystem/tokenize/tokenize_json.py:183-197
# asked: {"lines": [183, 196, 197], "branches": []}
# gained: {"lines": [183, 196, 197], "branches": []}

import pytest
from typesystem.fields import Field
from typesystem.schemas import Schema
from typesystem.tokenize.tokenize_json import validate_json
from typesystem.base import ParseError
from unittest.mock import MagicMock

@pytest.fixture
def mock_validator():
    # Create a mock validator that always returns valid
    mock = MagicMock(spec=Field)
    mock.validate.return_value = ({"key": "value"}, [])
    return mock

@pytest.fixture
def invalid_mock_validator():
    # Create a mock validator that always returns an error
    mock = MagicMock(spec=Field)
    mock.validate.return_value = (None, ["Validation error"])
    return mock

def test_validate_json_with_valid_string(mock_validator):
    content = '{"key": "value"}'
    result = validate_json(content, mock_validator)
    assert result[0] == {"key": "value"}
    assert result[1] == []

def test_validate_json_with_invalid_string(invalid_mock_validator):
    content = '{"key": "value"'  # Missing closing brace
    with pytest.raises(ParseError) as exc_info:
        validate_json(content, invalid_mock_validator)
    assert "Expecting ',' delimiter" in str(exc_info.value)

def test_validate_json_with_bytes(mock_validator):
    content = b'{"key": "value"}'
    result = validate_json(content, mock_validator)
    assert result[0] == {"key": "value"}
    assert result[1] == []

def test_validate_json_with_invalid_bytes(invalid_mock_validator):
    content = b'{"key": "value"'  # Missing closing brace
    with pytest.raises(ParseError) as exc_info:
        validate_json(content, invalid_mock_validator)
    assert "Expecting ',' delimiter" in str(exc_info.value)
