# file: string_utils/generation.py:41-60
# asked: {"lines": [41, 53, 54, 56, 57, 58, 60], "branches": [[53, 54], [53, 56]]}
# gained: {"lines": [41, 53, 54, 56, 57, 58, 60], "branches": [[53, 54], [53, 56]]}

import pytest
from string_utils.generation import random_string

def test_random_string_valid_size():
    result = random_string(10)
    assert isinstance(result, str)
    assert len(result) == 10

def test_random_string_min_size():
    result = random_string(1)
    assert isinstance(result, str)
    assert len(result) == 1

def test_random_string_invalid_size_string():
    with pytest.raises(ValueError, match='size must be >= 1'):
        random_string("ten")

def test_random_string_invalid_size_negative():
    with pytest.raises(ValueError, match='size must be >= 1'):
        random_string(-5)

def test_random_string_invalid_size_zero():
    with pytest.raises(ValueError, match='size must be >= 1'):
        random_string(0)
