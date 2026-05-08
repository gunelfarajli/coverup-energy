# file: sty/primitive.py:181-193
# asked: {"lines": [185, 187, 189, 191, 193], "branches": [[187, 189], [187, 193], [189, 187], [189, 191]]}
# gained: {"lines": [185, 187, 189, 191, 193], "branches": [[187, 189], [187, 193], [189, 187], [189, 191]]}

import pytest
from sty.primitive import Register  # Ensure to import the Register class

class TestRegister:
    @pytest.fixture
    def register(self, monkeypatch):
        # Create an instance of Register
        reg = Register()
        # Dynamically add attributes to the Register instance
        reg.color1 = 'red'
        reg.color2 = 'blue'
        reg.color3 = 'green'
        return reg

    def test_as_dict_with_attributes(self, register):
        expected = {
            'color1': 'red',
            'color2': 'blue',
            'color3': 'green'
        }
        result = register.as_dict()
        assert result == expected

    def test_as_dict_with_no_attributes(self):
        reg = Register()
        result = reg.as_dict()
        assert result == {}
