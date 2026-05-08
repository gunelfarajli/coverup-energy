# file: string_utils/validation.py:497-513
# asked: {"lines": [510, 511, 513], "branches": [[510, 511], [510, 513]]}
# gained: {"lines": [510, 511, 513], "branches": [[510, 511], [510, 513]]}

import pytest
from string_utils.validation import is_pangram, is_full_string

def test_is_pangram_empty_string():
    assert not is_pangram('')

def test_is_pangram_none():
    assert not is_pangram(None)

def test_is_pangram_spaces_only():
    assert not is_pangram('   ')

def test_is_pangram_valid():
    assert is_pangram('The quick brown fox jumps over the lazy dog')

def test_is_pangram_invalid():
    assert not is_pangram('hello world')

def test_is_pangram_with_extra_spaces():
    assert is_pangram('  The quick brown fox jumps over the lazy dog  ')
