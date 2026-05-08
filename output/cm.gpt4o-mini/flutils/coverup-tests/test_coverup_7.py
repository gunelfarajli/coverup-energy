# file: flutils/packages.py:169-292
# asked: {"lines": [233, 239, 240, 241, 246, 247, 248, 249, 250, 251, 254, 278, 283, 284, 285, 286, 289], "branches": [[232, 233], [237, 246], [238, 239], [246, 247], [246, 248], [248, 249], [248, 254], [272, 278], [280, 283], [283, 284], [283, 289]]}
# gained: {"lines": [278, 283, 289], "branches": [[272, 278], [280, 283], [283, 289]]}

import pytest
from flutils.packages import bump_version

def test_bump_version_minor_alpha_increments():
    # Test case for minor version bump with alpha pre-release
    result = bump_version('1.2.3', position=1, pre_release='a')
    assert result == '1.3a0'

def test_bump_version_minor_alpha_increments_existing():
    # Test case for existing minor version with alpha pre-release
    result = bump_version('1.2.4a0', pre_release='a')
    assert result == '1.2.4a1'

def test_bump_version_minor_beta_increments():
    # Test case for minor version bump with beta pre-release
    result = bump_version('1.2.4a1', pre_release='b')
    assert result == '1.2.4b0'

def test_bump_version_minor_beta_increments_existing():
    # Test case for existing minor version with beta pre-release
    result = bump_version('1.2.4b0')
    assert result == '1.2.4'

def test_bump_version_patch_alpha_increments():
    # Test case for patch version bump with alpha pre-release
    result = bump_version('1.2.4', position=2, pre_release='a')
    assert result == '1.2.5a0'

def test_bump_version_patch_beta_increments():
    # Test case for patch version bump with beta pre-release
    result = bump_version('1.2.4', position=2, pre_release='b')
    assert result == '1.2.5b0'

def test_bump_version_patch_beta_increments_existing():
    # Test case for existing patch version with beta pre-release
    result = bump_version('1.2.4b0')
    assert result == '1.2.4'

def test_bump_version_patch_increments():
    # Test case for patch version bump without pre-release
    result = bump_version('1.2.4')
    assert result == '1.2.5'

def test_bump_version_major_increments():
    # Test case for major version bump
    result = bump_version('1.2.4', position=0)
    assert result == '2.0'

def test_bump_version_invalid_position():
    # Test case for invalid position
    with pytest.raises(ValueError):
        bump_version('1.2.4', position=3)

def test_bump_version_invalid_pre_release():
    # Test case for invalid pre-release
    with pytest.raises(ValueError):
        bump_version('1.2.4', pre_release='invalid')
