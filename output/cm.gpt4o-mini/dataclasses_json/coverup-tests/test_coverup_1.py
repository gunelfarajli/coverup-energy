# file: dataclasses_json/mm.py:49-66
# asked: {"lines": [49, 50, 51, 52, 54, 55, 57, 59, 60, 61, 63, 64, 66], "branches": [[51, 52], [51, 54], [54, 55], [54, 57], [60, 61], [60, 63], [63, 64], [63, 66]]}
# gained: {"lines": [49, 50, 51, 52, 54, 55, 57, 59, 60, 61, 63, 64, 66], "branches": [[51, 52], [51, 54], [54, 55], [54, 57], [60, 61], [60, 63], [63, 64], [63, 66]]}

import pytest
from datetime import datetime
from marshmallow.exceptions import ValidationError
from dataclasses_json.mm import _IsoField

@pytest.fixture
def iso_field():
    return _IsoField(required=True)

def test_serialize_valid_date(iso_field):
    date_value = datetime(2023, 10, 1)
    serialized = iso_field._serialize(date_value, None, None)
    assert serialized == "2023-10-01T00:00:00"

def test_serialize_none_not_required(iso_field):
    iso_field.required = False
    serialized = iso_field._serialize(None, None, None)
    assert serialized is None

def test_serialize_none_required(iso_field):
    with pytest.raises(ValidationError) as excinfo:
        iso_field._serialize(None, None, None)
    assert str(excinfo.value) == iso_field.default_error_messages["required"]

def test_deserialize_valid_iso_format(iso_field):
    date_string = "2023-10-01T00:00:00"
    deserialized = iso_field._deserialize(date_string, None, None)
    assert deserialized == datetime(2023, 10, 1)

def test_deserialize_none_not_required(iso_field):
    iso_field.required = False
    deserialized = iso_field._deserialize(None, None, None)
    assert deserialized is None

def test_deserialize_none_required(iso_field):
    with pytest.raises(ValidationError) as excinfo:
        iso_field._deserialize(None, None, None)
    assert str(excinfo.value) == iso_field.default_error_messages["required"]

def test_deserialize_invalid_iso_format(iso_field):
    invalid_date_string = "invalid-date"
    with pytest.raises(ValueError):
        iso_field._deserialize(invalid_date_string, None, None)
