# file: pysnooper/pycompat.py:17-22
# asked: {"lines": [17, 18, 21, 22], "branches": []}
# gained: {"lines": [17, 18, 21, 22], "branches": []}

import abc
import pytest
import sys

def test_ABC_class(monkeypatch):
    # Ensure abc.ABC is not available to trigger the custom ABC class
    monkeypatch.delattr(abc, 'ABC', raising=False)
    
    from pysnooper.pycompat import ABC

    class TestABC(ABC):
        pass

    assert issubclass(TestABC, ABC)
    assert isinstance(TestABC(), TestABC)
