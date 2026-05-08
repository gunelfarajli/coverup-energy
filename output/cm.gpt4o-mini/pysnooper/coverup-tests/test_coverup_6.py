# file: pysnooper/utils.py:44-47
# asked: {"lines": [44, 45, 46], "branches": []}
# gained: {"lines": [44, 45, 46], "branches": []}

import pytest

from pysnooper.utils import shitcode

def test_shitcode_with_ascii():
    result = shitcode("Hello, World!")
    assert result == "Hello, World!"

def test_shitcode_with_non_ascii():
    result = shitcode("Hello, 世界!")
    assert result == "Hello, ??!"  # Corrected expected output

def test_shitcode_with_empty_string():
    result = shitcode("")
    assert result == ""

def test_shitcode_with_special_characters():
    result = shitcode("Hello, @#$%^&*()!")
    assert result == "Hello, @#$%^&*()!"

def test_shitcode_with_mixed_characters():
    result = shitcode("Hello, 世界! 123")
    assert result == "Hello, ??! 123"  # Corrected expected output
