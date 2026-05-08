# file: dataclasses_json/undefined.py:79-118
# asked: {"lines": [79, 80, 86, 87, 88, 89, 90, 91, 93, 94, 95, 96, 98, 99, 100, 101, 102, 103, 104, 105, 107, 108, 109, 110, 112, 113, 114, 115, 116, 118], "branches": []}
# gained: {"lines": [79, 80, 86, 87, 88, 89, 90, 91, 93, 94, 95, 96, 98, 99, 100, 101, 102, 103, 104, 105, 107, 108, 109, 110, 112, 113, 114, 115, 116, 118], "branches": []}

import pytest
from dataclasses import dataclass
from dataclasses_json.undefined import _IgnoreUndefinedParameters

@dataclass
class DummyClass:
    a: int
    b: str = "default"

class TestIgnoreUndefinedParameters:

    def test_handle_from_dict(self):
        kvs = {'a': 1, 'b': 'test', 'c': 3}  # 'c' is an undefined parameter
        result = _IgnoreUndefinedParameters.handle_from_dict(DummyClass, kvs)
        assert result == {'a': 1, 'b': 'test'}  # Only known parameters should be returned

    def test_create_init(self):
        init_func = _IgnoreUndefinedParameters.create_init(DummyClass)
        instance = DummyClass(1)  # Only 'a' is provided, 'b' should take default
        assert instance.a == 1
        assert instance.b == "default"

        # Test with additional kwargs
        init_func(instance, a=1, b='new_value', c=42)  # 'c' is ignored, 'a' must be provided
        assert instance.b == 'new_value'  # 'b' should be updated
        assert instance.a == 1  # 'a' should remain unchanged
