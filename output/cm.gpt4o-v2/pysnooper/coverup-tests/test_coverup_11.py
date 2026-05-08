# file: pysnooper/utils.py:62-64
# asked: {"lines": [62, 64], "branches": []}
# gained: {"lines": [62, 64], "branches": []}

import re
import pytest
from pysnooper.utils import normalize_repr

DEFAULT_REPR_RE = re.compile(' at 0x[a-f0-9A-F]{4,}')

def test_normalize_repr():
    # Test case where the memory address is present
    item_repr_with_address = "<object at 0x1234abcd>"
    expected_result = "<object>"
    assert normalize_repr(item_repr_with_address) == expected_result

    # Test case where the memory address is not present
    item_repr_without_address = "<object>"
    expected_result = "<object>"
    assert normalize_repr(item_repr_without_address) == expected_result

    # Test case where the memory address is in a different format
    item_repr_different_format = "<object at 0x123>"
    expected_result = "<object at 0x123>"
    assert normalize_repr(item_repr_different_format) == expected_result

    # Test case where the input is an empty string
    item_repr_empty = ""
    expected_result = ""
    assert normalize_repr(item_repr_empty) == expected_result
