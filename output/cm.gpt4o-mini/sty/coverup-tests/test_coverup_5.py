# file: sty/primitive.py:72-76
# asked: {"lines": [72, 73, 74, 75, 76], "branches": []}
# gained: {"lines": [72, 73, 74, 75, 76], "branches": []}

import pytest
from sty.primitive import Register  # Adjust the import based on the actual module structure

class TestRegister:
    def test_register_initialization(self):
        reg = Register()
        
        # Assert that the renderfuncs is initialized as an empty dictionary
        assert isinstance(reg.renderfuncs, dict)
        assert len(reg.renderfuncs) == 0
        
        # Assert that is_muted is initialized to False
        assert reg.is_muted is False
        
        # Assert that eightbit_call returns the input value
        assert reg.eightbit_call(5) == 5
        
        # Assert that rgb_call returns a tuple of the input values
        assert reg.rgb_call(255, 0, 0) == (255, 0, 0)
