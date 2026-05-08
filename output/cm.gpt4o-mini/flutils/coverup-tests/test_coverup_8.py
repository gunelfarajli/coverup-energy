# file: flutils/packages.py:169-292
# asked: {"lines": [233, 239, 240, 241, 246, 247, 248, 249, 250, 251, 254, 284, 285, 286], "branches": [[232, 233], [237, 246], [238, 239], [246, 247], [246, 248], [248, 249], [248, 254], [283, 284]]}
# gained: {"lines": [246, 248, 254], "branches": [[237, 246], [246, 248], [248, 254]]}

import pytest
from flutils.packages import bump_version

def test_bump_version_minor_alpha_a():
    # Test bumping minor version with pre-release 'a'
    result = bump_version('1.2.3', position=1, pre_release='a')
    assert result == '1.3a0'

def test_bump_version_minor_alpha_b():
    # Test bumping minor version with pre-release 'b'
    result = bump_version('1.2.3', position=1, pre_release='b')
    assert result == '1.3b0'

def test_bump_version_patch_alpha_a():
    # Test bumping patch version with pre-release 'a'
    result = bump_version('1.2.3', position=2, pre_release='a')
    assert result == '1.2.4a0'

def test_bump_version_patch_alpha_b():
    # Test bumping patch version with pre-release 'b'
    result = bump_version('1.2.3', position=2, pre_release='b')
    assert result == '1.2.4b0'

def test_bump_version_patch_b():
    # Test bumping patch version from a pre-release 'b'
    result = bump_version('1.2.4b0', position=2)
    assert result == '1.2.4'

def test_bump_version_patch_b_increment():
    # Test incrementing patch version with pre-release 'b'
    result = bump_version('1.2.4b1', position=2)
    assert result == '1.2.4'

def test_bump_version_major_to_pre_release():
    # Test trying to bump major version to a pre-release version
    with pytest.raises(ValueError):
        bump_version('1.2.3', position=0, pre_release='a')

def test_bump_version_invalid_position():
    # Test invalid position
    with pytest.raises(ValueError):
        bump_version('1.2.3', position=3)

def test_bump_version_invalid_pre_release():
    # Test invalid pre-release value
    with pytest.raises(ValueError):
        bump_version('1.2.3', pre_release='invalid')
