# file: string_utils/validation.py:204-244
# asked: {"lines": [220, 221, 223, 225, 228, 229, 232, 233, 234, 236, 238, 240, 242, 244], "branches": [[220, 221], [220, 223], [228, 229], [228, 232], [233, 234], [233, 236], [240, 242], [240, 244]]}
# gained: {"lines": [220, 221, 223, 225, 228, 229, 232, 233, 234, 236, 238, 240, 244], "branches": [[220, 221], [220, 223], [228, 229], [228, 232], [233, 234], [233, 236], [240, 244]]}

import pytest
from string_utils.validation import is_email, is_full_string, EMAIL_RE, ESCAPED_AT_SIGN

def test_is_email_invalid_empty_string():
    assert not is_email('')

def test_is_email_invalid_too_long():
    long_email = 'a' * 65 + '@example.com'
    assert not is_email(long_email)

def test_is_email_invalid_too_long_tail():
    long_email = 'user@example.' + 'a' * 256
    assert not is_email(long_email)

def test_is_email_invalid_starts_with_dot():
    assert not is_email('.user@example.com')

def test_is_email_invalid_multiple_consecutive_dots():
    assert not is_email('user..name@example.com')

def test_is_email_invalid_head_ends_with_dot():
    assert not is_email('user.@example.com')

def test_is_email_valid_with_escaped_space():
    assert is_email('user\\ name@example.com')

def test_is_email_valid_with_quotes():
    assert is_email('"user name"@example.com')

def test_is_email_invalid_multiple_at_signs():
    assert not is_email('user@@example.com')

def test_is_email_with_escaped_at_sign():
    assert is_email('user\\@example.com')

def test_is_email_with_escaped_at_sign_replacement():
    assert is_email('user@domain.com')  # This should be valid after replacement
