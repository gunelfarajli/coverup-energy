# file: pymonet/maybe.py:140-151
# asked: {"lines": [140, 147, 149, 150, 151], "branches": [[149, 150], [149, 151]]}
# gained: {"lines": [140, 147, 149, 150, 151], "branches": [[149, 150], [149, 151]]}

import pytest
from pymonet.maybe import Maybe
from pymonet.lazy import Lazy

class TestMaybe:
    @pytest.fixture
    def nothing(self):
        return Maybe(value=None, is_nothing=True)

    @pytest.fixture
    def just_value(self):
        return Maybe(value=42, is_nothing=False)

    def test_to_lazy_nothing(self, nothing):
        lazy_result = nothing.to_lazy()
        assert isinstance(lazy_result, Lazy)
        assert lazy_result.constructor_fn() is None

    def test_to_lazy_just(self, just_value):
        lazy_result = just_value.to_lazy()
        assert isinstance(lazy_result, Lazy)
        assert lazy_result.constructor_fn() == 42
