# file: pysnooper/utils.py:44-47
# asked: {"lines": [44, 45, 46], "branches": []}
# gained: {"lines": [44, 45, 46], "branches": []}

import pytest
from pysnooper.utils import shitcode

def test_shitcode_ascii():
    result = shitcode("hello")
    assert result == "hello"

def test_shitcode_non_ascii():
    result = shitcode("hello😊")
    assert result == "hello?"

def test_shitcode_mixed():
    result = shitcode("hello😊world")
    assert result == "hello?world"

def test_shitcode_empty():
    result = shitcode("")
    assert result == ""

def test_shitcode_all_non_ascii():
    result = shitcode("😊😊😊")
    assert result == "???"
