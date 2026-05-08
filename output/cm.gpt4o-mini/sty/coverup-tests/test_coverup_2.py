# file: sty/primitive.py:158-168
# asked: {"lines": [158, 163, 165, 166, 167, 168], "branches": [[165, 0], [165, 166], [167, 165], [167, 168]]}
# gained: {"lines": [158, 163, 165, 166, 167, 168], "branches": [[165, 0], [165, 166], [167, 165], [167, 168]]}

import pytest
from sty.primitive import Register, Style

@pytest.fixture
def register():
    return Register()

def test_mute_register(register):
    # Ensure initial state
    assert not hasattr(register, 'is_muted') or not register.is_muted

    # Call mute method
    register.mute()

    # Check if is_muted is set to True
    assert register.is_muted is True

    # Create a Style instance and assign it to an attribute
    register.test_style = Style('test_style')

    # Call mute method again to check if it handles existing styles
    register.mute()

    # Verify that the attribute remains a Style instance
    assert isinstance(register.test_style, Style)
