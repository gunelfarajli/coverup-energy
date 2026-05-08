# file: sty/primitive.py:170-179
# asked: {"lines": [170, 174, 176, 177, 178, 179], "branches": [[176, 0], [176, 177], [178, 176], [178, 179]]}
# gained: {"lines": [170, 174, 176, 177, 178, 179], "branches": [[176, 0], [176, 177], [178, 176], [178, 179]]}

import pytest
from sty.primitive import Register, Style

@pytest.fixture
def register():
    reg = Register()
    reg.is_muted = True
    reg.some_style = Style(value='some_style_value')
    return reg

def test_unmute(register):
    register.unmute()
    assert not register.is_muted
    assert isinstance(register.some_style, Style)

def test_unmute_with_multiple_styles(register):
    register.is_muted = True
    register.style_one = Style(value='style_one_value')
    register.style_two = Style(value='style_two_value')
    
    register.unmute()
    
    assert not register.is_muted
    assert isinstance(register.style_one, Style)
    assert isinstance(register.style_two, Style)
