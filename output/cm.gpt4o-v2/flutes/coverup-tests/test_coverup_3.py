# file: flutes/structure.py:39-46
# asked: {"lines": [39, 46], "branches": []}
# gained: {"lines": [39, 46], "branches": []}

import pytest
from flutes.structure import register_no_map_class

def test_register_no_map_class(monkeypatch):
    class CustomContainer:
        pass

    # Create a mock set to replace _NO_MAP_TYPES
    mock_no_map_types = set()
    monkeypatch.setattr('flutes.structure._NO_MAP_TYPES', mock_no_map_types)

    # Ensure _NO_MAP_TYPES is initially empty
    assert CustomContainer not in mock_no_map_types

    # Register the custom container class
    register_no_map_class(CustomContainer)

    # Verify that the class is now in _NO_MAP_TYPES
    assert CustomContainer in mock_no_map_types

    # Clean up by removing the class from _NO_MAP_TYPES
    mock_no_map_types.remove(CustomContainer)
    assert CustomContainer not in mock_no_map_types
