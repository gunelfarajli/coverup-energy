# file: flutils/packages.py:112-127
# asked: {"lines": [112, 115, 116, 118, 119, 120, 121, 124, 125, 126, 127], "branches": [[118, 119], [118, 124], [124, 125], [124, 127]]}
# gained: {"lines": [112, 115, 116, 118, 119, 120, 121, 124, 125, 126, 127], "branches": [[118, 119], [118, 124], [124, 125], [124, 127]]}

import pytest

from flutils.packages import _build_version_bump_position

def test_build_version_bump_position_valid_positive():
    assert _build_version_bump_position(0) == 0
    assert _build_version_bump_position(1) == 1
    assert _build_version_bump_position(2) == 2

def test_build_version_bump_position_valid_negative():
    assert _build_version_bump_position(-1) == 2  # pos_max (2) + (-1) = 1
    assert _build_version_bump_position(-2) == 1  # pos_max (2) + (-2) = 0
    assert _build_version_bump_position(-3) == 0  # pos_max (2) + (-3) = -1

def test_build_version_bump_position_out_of_bounds():
    with pytest.raises(ValueError) as excinfo:
        _build_version_bump_position(-4)
    assert str(excinfo.value) == "The given value for 'position', -4, must be an 'int' between (-3) and (2)."

    with pytest.raises(ValueError) as excinfo:
        _build_version_bump_position(3)
    assert str(excinfo.value) == "The given value for 'position', 3, must be an 'int' between (-3) and (2)."
