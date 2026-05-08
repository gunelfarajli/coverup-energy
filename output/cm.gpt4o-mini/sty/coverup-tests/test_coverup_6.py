# file: sty/primitive.py:132-140
# asked: {"lines": [132, 139, 140], "branches": []}
# gained: {"lines": [132, 139, 140], "branches": []}

import pytest
from unittest.mock import MagicMock
from sty.rendertype import RenderType
from sty.primitive import Register

class CustomRenderType(RenderType):
    args = [int, int, int]

def test_set_rgb_call(monkeypatch):
    register = Register()
    mock_func = MagicMock()
    register.renderfuncs[CustomRenderType] = mock_func

    register.set_rgb_call(CustomRenderType)

    assert register.rgb_call == mock_func
    mock_func.assert_not_called()  # Ensure the function has not been called yet

    # Call the rgb_call to ensure it works as expected
    register.rgb_call(10, 20, 30)
    mock_func.assert_called_once_with(10, 20, 30)  # Verify it was called with the correct arguments
