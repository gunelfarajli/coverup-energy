# file: flutils/decorators.py:61-69
# asked: {"lines": [62, 63, 65, 66, 68, 69], "branches": [[62, 63], [62, 65], [65, 66], [65, 68]]}
# gained: {"lines": [62, 63, 65, 68, 69], "branches": [[62, 63], [62, 65], [65, 68]]}

import pytest
import asyncio
from flutils.decorators import cached_property

class TestCachedProperty:
    class Dummy:
        @cached_property
        def value(self):
            return 42

    @pytest.mark.asyncio
    async def test_cached_property_with_coroutine_function(self, monkeypatch):
        async def async_value(self):
            await asyncio.sleep(0.1)
            return 42

        obj = self.Dummy()
        monkeypatch.setattr(obj, 'value', async_value.__get__(obj))
        
        result = await obj.value
        assert result == 42

    def test_cached_property_without_coroutine_function(self):
        obj = self.Dummy()
        result = obj.value
        assert result == 42

    def test_cached_property_return_self_when_obj_is_none(self):
        prop = cached_property(lambda: 42)
        result = prop.__get__(None, None)
        assert result is prop
