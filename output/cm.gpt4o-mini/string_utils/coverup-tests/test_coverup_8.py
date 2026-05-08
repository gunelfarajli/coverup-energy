# file: string_utils/validation.py:116-138
# asked: {"lines": [135, 136, 138], "branches": [[135, 136], [135, 138]]}
# gained: {"lines": [135, 136, 138], "branches": [[135, 136], [135, 138]]}

import pytest
from string_utils.errors import InvalidInputError
from string_utils.validation import is_number

def test_is_number_invalid_type():
    with pytest.raises(InvalidInputError) as exc_info:
        is_number(123)
    assert str(exc_info.value) == 'Expected "str", received "int"'

    with pytest.raises(InvalidInputError) as exc_info:
        is_number(3.14)
    assert str(exc_info.value) == 'Expected "str", received "float"'

    with pytest.raises(InvalidInputError) as exc_info:
        is_number(None)
    assert str(exc_info.value) == 'Expected "str", received "NoneType"'

def test_is_number_valid_cases():
    assert is_number('42') is True
    assert is_number('19.99') is True
    assert is_number('-9.12') is True
    assert is_number('1e3') is True

def test_is_number_invalid_cases():
    assert is_number('1 2 3') is False
    assert is_number('abc') is False
    assert is_number('') is False
