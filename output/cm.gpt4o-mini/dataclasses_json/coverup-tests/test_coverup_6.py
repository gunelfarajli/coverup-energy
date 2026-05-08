# file: dataclasses_json/undefined.py:169-191
# asked: {"lines": [176, 177, 179, 181, 182, 183, 184, 185, 189, 191], "branches": [[183, 184], [183, 185], [185, 189], [185, 191]]}
# gained: {"lines": [176, 177, 179, 181, 182, 183, 184, 185, 189, 191], "branches": [[183, 184], [183, 185], [185, 189]]}

import pytest
from dataclasses import dataclass, field
from dataclasses_json.undefined import _CatchAllUndefinedParameters

@dataclass
class TestDataClass:
    value: int = field(default=42)
    factory_value: int = field(default_factory=lambda: 100)

def test_get_default_with_default():
    field_info = TestDataClass.__dataclass_fields__['value']
    result = _CatchAllUndefinedParameters._get_default(field_info)
    assert result == 42

def test_get_default_with_default_factory():
    field_info = TestDataClass.__dataclass_fields__['factory_value']
    result = _CatchAllUndefinedParameters._get_default(field_info)
    assert result == 100

def test_get_default_with_no_default_or_factory():
    @dataclass
    class EmptyDataClass:
        empty_value: int = field(default_factory=lambda: _CatchAllUndefinedParameters._SentinelNoDefault)

    field_info = EmptyDataClass.__dataclass_fields__['empty_value']
    result = _CatchAllUndefinedParameters._get_default(field_info)
    assert result == _CatchAllUndefinedParameters._SentinelNoDefault
