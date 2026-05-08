# file: dataclasses_json/core.py:211-231
# asked: {"lines": [212, 216, 217, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 230, 231], "branches": [[212, 216], [212, 221], [216, 217], [216, 219], [221, 222], [221, 225], [225, 226], [225, 230]]}
# gained: {"lines": [212, 216, 217, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 230, 231], "branches": [[212, 216], [212, 221], [216, 217], [216, 219], [221, 222], [221, 225], [225, 226], [225, 230]]}

import pytest
from datetime import datetime, timezone
from decimal import Decimal
from uuid import UUID
from dataclasses_json.utils import _issubclass_safe
from dataclasses_json.core import _support_extended_types

def test_support_extended_types_datetime_valid():
    field_type = datetime
    field_value = datetime(2021, 1, 1, tzinfo=timezone.utc)
    result = _support_extended_types(field_type, field_value)
    assert result == field_value

def test_support_extended_types_datetime_timestamp():
    field_type = datetime
    field_value = datetime(2021, 1, 1).timestamp()
    tz = datetime.now(timezone.utc).astimezone().tzinfo
    expected_result = datetime.fromtimestamp(field_value, tz=tz)
    result = _support_extended_types(field_type, field_value)
    assert result == expected_result

def test_support_extended_types_decimal_valid():
    field_type = Decimal
    field_value = Decimal('10.5')
    result = _support_extended_types(field_type, field_value)
    assert result == field_value

def test_support_extended_types_decimal_from_float():
    field_type = Decimal
    field_value = 10.5
    expected_result = Decimal(field_value)
    result = _support_extended_types(field_type, field_value)
    assert result == expected_result

def test_support_extended_types_uuid_valid():
    field_type = UUID
    field_value = UUID('12345678-1234-5678-1234-567812345678')
    result = _support_extended_types(field_type, field_value)
    assert result == field_value

def test_support_extended_types_uuid_from_string():
    field_type = UUID
    field_value = '12345678-1234-5678-1234-567812345678'
    expected_result = UUID(field_value)
    result = _support_extended_types(field_type, field_value)
    assert result == expected_result

def test_support_extended_types_other_type():
    field_type = str
    field_value = "test string"
    result = _support_extended_types(field_type, field_value)
    assert result == field_value
