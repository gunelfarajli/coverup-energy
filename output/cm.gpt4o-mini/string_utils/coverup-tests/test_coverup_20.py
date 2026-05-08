# file: string_utils/validation.py:532-552
# asked: {"lines": [547, 548, 550, 552], "branches": [[547, 548], [547, 550]]}
# gained: {"lines": [547, 548, 550, 552], "branches": [[547, 548], [547, 550]]}

import pytest
import re
from string_utils.validation import is_slug, is_full_string

def test_is_slug_invalid_empty():
    assert not is_slug('')  # Empty string should return False

def test_is_slug_invalid_none():
    assert not is_slug(None)  # None should return False

def test_is_slug_invalid_spaces():
    assert not is_slug('   ')  # String with only spaces should return False

def test_is_slug_valid():
    assert is_slug('my-blog-post-title')  # Valid slug should return True

def test_is_slug_invalid_capitalization():
    assert not is_slug('My blog post title')  # Invalid slug due to spaces and capitalization

def test_is_slug_invalid_special_characters():
    assert not is_slug('my_blog_post_title')  # Invalid slug due to underscore

def test_is_slug_valid_with_custom_separator():
    assert is_slug('my_blog_post_title', separator='_')  # Valid slug with custom separator

def test_is_slug_valid_with_multiple_separators():
    assert not is_slug('my--blog--post--title', separator='--')  # Invalid slug due to multiple separators
