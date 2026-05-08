# file: flutils/decorators.py:71-79
# asked: {"lines": [71, 73, 74, 75, 76, 77, 79], "branches": []}
# gained: {"lines": [71], "branches": []}

import pytest
import asyncio
from flutils.decorators import cached_property

class TestCachedProperty:
    
    @pytest.fixture
    def mock_obj(self, monkeypatch):
        class MockObj:
            pass
        return MockObj()

    @pytest.mark.asyncio
    async def test_wrap_in_coroutine(self, mock_obj):
        # Arrange
        async def sample_func(obj):
            return "result"

        # Act
        cached_prop = cached_property(sample_func)
        wrapped_coroutine = cached_prop._wrap_in_coroutine(mock_obj)
        result = await wrapped_coroutine

        # Assert
        assert result == "result"
        assert mock_obj.__dict__[sample_func.__name__] is not None
        assert isinstance(mock_obj.__dict__[sample_func.__name__], asyncio.Future)
