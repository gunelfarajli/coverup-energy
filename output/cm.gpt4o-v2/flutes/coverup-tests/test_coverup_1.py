# file: flutes/structure.py:49-57
# asked: {"lines": [49, 50, 55, 56, 57], "branches": []}
# gained: {"lines": [49, 50, 55, 56, 57], "branches": []}

import pytest
from flutes.structure import _no_map_type, _NO_MAP_INSTANCE_ATTR

def test_no_map_type():
    # Test with a built-in type, e.g., list
    new_list_type = _no_map_type(list)
    assert new_list_type.__name__ == '_no_maplist'
    assert issubclass(new_list_type, list)
    assert getattr(new_list_type(), _NO_MAP_INSTANCE_ATTR) is True

    # Test with a user-defined class
    class MyClass:
        pass

    new_myclass_type = _no_map_type(MyClass)
    assert new_myclass_type.__name__ == '_no_mapMyClass'
    assert issubclass(new_myclass_type, MyClass)
    assert getattr(new_myclass_type(), _NO_MAP_INSTANCE_ATTR) is True

    # Clean up the cache to avoid state pollution
    _no_map_type.cache_clear()
