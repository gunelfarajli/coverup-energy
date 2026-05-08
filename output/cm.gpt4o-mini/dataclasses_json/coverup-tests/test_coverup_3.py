# file: dataclasses_json/undefined.py:269-273
# asked: {"lines": [269, 270, 273], "branches": []}
# gained: {"lines": [269, 270, 273], "branches": []}

import pytest
from marshmallow import ValidationError
from dataclasses_json.undefined import UndefinedParameterError

def test_undefined_parameter_error():
    with pytest.raises(UndefinedParameterError) as excinfo:
        raise UndefinedParameterError("This is an undefined parameter error.")
    
    assert str(excinfo.value) == "This is an undefined parameter error."
    assert isinstance(excinfo.value, UndefinedParameterError)

def test_validation_error_with_undefined_parameter_error():
    with pytest.raises(ValidationError) as excinfo:
        raise UndefinedParameterError("Validation failed due to undefined parameter.")
    
    assert str(excinfo.value) == "Validation failed due to undefined parameter."
    assert isinstance(excinfo.value, UndefinedParameterError)
