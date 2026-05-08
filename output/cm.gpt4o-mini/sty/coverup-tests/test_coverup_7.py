# file: sty/primitive.py:93-120
# asked: {"lines": [99, 100, 102, 104, 107, 108, 113, 116, 117, 120], "branches": [[99, 100], [99, 102], [104, 107], [104, 116], [107, 108], [107, 113], [116, 117], [116, 120]]}
# gained: {"lines": [99, 100, 102, 104, 107, 108, 113, 116, 117, 120], "branches": [[99, 100], [99, 102], [104, 107], [104, 116], [107, 108], [107, 113], [116, 117], [116, 120]]}

import pytest
from sty.primitive import Register

@pytest.fixture
def register():
    return Register()

def test_call_muted(register, monkeypatch):
    register.is_muted = True
    result = register(42)
    assert result == ""

def test_call_one_int(register):
    register.eightbit_call = lambda x: f"8bit color: {x}"
    result = register(42)
    assert result == "8bit color: 42"

def test_call_one_str(register):
    register.red = "This is red"
    result = register("red")
    assert result == "This is red"

def test_call_three_ints(register):
    register.rgb_call = lambda r, g, b: f"RGB: ({r}, {g}, {b})"
    result = register(102, 49, 42)
    assert result == "RGB: (102, 49, 42)"

def test_call_invalid_args(register):
    result = register(1, 2, 3, 4)
    assert result == ""
