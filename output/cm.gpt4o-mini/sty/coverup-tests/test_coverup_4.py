# file: sty/primitive.py:142-156
# asked: {"lines": [142, 150, 153, 154, 155, 156], "branches": [[153, 0], [153, 154], [155, 153], [155, 156]]}
# gained: {"lines": [142, 150, 153, 154, 155], "branches": [[153, 0], [153, 154], [155, 153]]}

import pytest
from unittest.mock import Mock
from sty.primitive import Register
from sty.rendertype import RenderType

class MockStyle:
    pass

@pytest.fixture
def register():
    return Register()

def test_set_renderfunc_updates_renderfuncs(register):
    mock_func = Mock()
    register.set_renderfunc(RenderType, mock_func)
    assert register.renderfuncs[RenderType] == mock_func

def test_set_renderfunc_updates_styles(register):
    mock_func = Mock()
    register.set_renderfunc(RenderType, mock_func)
    
    # Create a mock style attribute
    style_attr = MockStyle()
    setattr(register, 'mock_style', style_attr)
    
    # Call set_renderfunc to trigger the update
    register.set_renderfunc(RenderType, mock_func)
    
    # Verify that the style attribute is set correctly
    assert getattr(register, 'mock_style') == style_attr
