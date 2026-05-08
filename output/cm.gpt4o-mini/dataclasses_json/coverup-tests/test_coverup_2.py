# file: dataclasses_json/undefined.py:130-131
# asked: {"lines": [130, 131], "branches": []}
# gained: {"lines": [130, 131], "branches": []}

import pytest
from dataclasses_json.undefined import _CatchAllUndefinedParameters

def test_sentinel_no_default_creation():
    sentinel = _CatchAllUndefinedParameters._SentinelNoDefault()
    assert isinstance(sentinel, _CatchAllUndefinedParameters._SentinelNoDefault)

def test_sentinel_no_default_equality():
    sentinel1 = _CatchAllUndefinedParameters._SentinelNoDefault()
    sentinel2 = _CatchAllUndefinedParameters._SentinelNoDefault()
    assert sentinel1 != sentinel2  # Different instances should not be equal
