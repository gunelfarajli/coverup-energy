# file: string_utils/validation.py:555-574
# asked: {"lines": [555, 571, 572, 574], "branches": [[571, 572], [571, 574]]}
# gained: {"lines": [555, 571, 572, 574], "branches": [[571, 572], [571, 574]]}

import pytest
from string_utils.errors import InvalidInputError
from string_utils.validation import contains_html

def test_contains_html_valid_input():
    assert contains_html('<div>Test</div>') is True
    assert contains_html('No HTML here!') is False

def test_contains_html_invalid_input():
    with pytest.raises(InvalidInputError):
        contains_html(None)
    
    with pytest.raises(InvalidInputError):
        contains_html(123)  # Non-string input

def test_contains_html_edge_cases():
    assert contains_html('<p>Paragraph</p>') is True
    assert contains_html('<a href="#">Link</a>') is True
    assert contains_html('Just text') is False
    assert contains_html('<script>alert("XSS")</script>') is True
