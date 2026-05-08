# file: flutils/packages.py:44-50
# asked: {"lines": [44, 45, 46, 47, 48, 49, 50], "branches": []}
# gained: {"lines": [44, 45, 46, 47, 48, 49, 50], "branches": []}

import pytest

from flutils.packages import _VersionPart  # Adjust the import statement to include the correct module

class TestVersionPart:
    def test_version_part_initialization(self):
        version_part = _VersionPart(pos=1, txt='1.0', num=1, pre_txt='', pre_num=0, name='version')
        
        assert version_part.pos == 1
        assert version_part.txt == '1.0'
        assert version_part.num == 1
        assert version_part.pre_txt == ''
        assert version_part.pre_num == 0
        assert version_part.name == 'version'

    def test_version_part_with_negative_values(self):
        version_part = _VersionPart(pos=-1, txt='0.1', num=0, pre_txt='pre', pre_num=-1, name='pre-release')
        
        assert version_part.pos == -1
        assert version_part.txt == '0.1'
        assert version_part.num == 0
        assert version_part.pre_txt == 'pre'
        assert version_part.pre_num == -1
        assert version_part.name == 'pre-release'
