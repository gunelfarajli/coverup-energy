# file: sty/primitive.py:122-130
# asked: {"lines": [122, 129, 130], "branches": []}
# gained: {"lines": [122, 129, 130], "branches": []}

import pytest
from unittest.mock import MagicMock
from sty.primitive import Register
from sty.rendertype import RenderType

class MockRenderType(RenderType):
    pass

@pytest.fixture
def register():
    reg = Register()
    reg.renderfuncs = {
        MockRenderType: MagicMock(return_value="mocked_function")
    }
    return reg

def test_set_eightbit_call(register):
    register.set_eightbit_call(MockRenderType)
    assert register.eightbit_call() == "mocked_function"
