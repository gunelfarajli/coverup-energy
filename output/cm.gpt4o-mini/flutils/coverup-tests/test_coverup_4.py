# file: flutils/decorators.py:57-59
# asked: {"lines": [57, 58, 59], "branches": []}
# gained: {"lines": [57, 58, 59], "branches": []}

import pytest

from flutils.decorators import cached_property

def test_cached_property_init():
    """Test the initialization of cached_property."""
    
    def sample_function():
        """This is a sample function."""
        return 42

    # Create an instance of cached_property
    cached_prop = cached_property(sample_function)

    # Assert that the docstring is set correctly
    assert cached_prop.__doc__ == "This is a sample function."
    # Assert that the function is stored correctly
    assert cached_prop.func == sample_function

def test_cached_property_docstring():
    """Test that the cached_property retains the docstring of the function."""
    
    def another_function():
        """Another function's docstring."""
        return "Hello, World!"

    cached_prop = cached_property(another_function)

    # Assert that the docstring is correctly assigned
    assert cached_prop.__doc__ == "Another function's docstring."
