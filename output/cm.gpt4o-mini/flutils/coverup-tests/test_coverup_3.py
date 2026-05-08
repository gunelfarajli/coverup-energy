# file: flutils/packages.py:90-95
# asked: {"lines": [90, 91, 92, 93, 94, 95], "branches": []}
# gained: {"lines": [90, 91, 92, 93, 94, 95], "branches": []}

import pytest

from flutils.packages import _VersionInfo, _VersionPart

def test_version_info_creation():
    version_info = _VersionInfo(version="1.0.0-alpha", 
                                 major=_VersionPart(pos=0, txt="1", num=1, pre_txt="", pre_num=0, name=""),
                                 minor=_VersionPart(pos=1, txt="0", num=0, pre_txt="", pre_num=0, name=""),
                                 patch=_VersionPart(pos=2, txt="0", num=0, pre_txt="", pre_num=0, name=""),
                                 pre_pos=0)
    
    assert version_info.version == "1.0.0-alpha"
    assert version_info.major.num == 1
    assert version_info.minor.num == 0
    assert version_info.patch.num == 0
    assert version_info.pre_pos == 0

def test_version_info_with_no_pre_release():
    version_info = _VersionInfo(version="2.1.3", 
                                 major=_VersionPart(pos=0, txt="2", num=2, pre_txt="", pre_num=0, name=""),
                                 minor=_VersionPart(pos=1, txt="1", num=1, pre_txt="", pre_num=0, name=""),
                                 patch=_VersionPart(pos=2, txt="3", num=3, pre_txt="", pre_num=0, name=""),
                                 pre_pos=-1)
    
    assert version_info.version == "2.1.3"
    assert version_info.major.num == 2
    assert version_info.minor.num == 1
    assert version_info.patch.num == 3
    assert version_info.pre_pos == -1
