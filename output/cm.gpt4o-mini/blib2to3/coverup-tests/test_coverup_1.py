# file: src/blib2to3/pgen2/grammar.py:85-96
# asked: {"lines": [85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 96], "branches": []}
# gained: {"lines": [85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 96], "branches": []}

import pytest
from blib2to3.pgen2.grammar import Grammar

@pytest.fixture
def grammar():
    return Grammar()

def test_initialization(grammar):
    assert isinstance(grammar.symbol2number, dict)
    assert isinstance(grammar.number2symbol, dict)
    assert isinstance(grammar.states, list)
    assert isinstance(grammar.dfas, dict)
    assert isinstance(grammar.labels, list)
    assert grammar.labels == [(0, "EMPTY")]
    assert isinstance(grammar.keywords, dict)
    assert isinstance(grammar.tokens, dict)
    assert isinstance(grammar.symbol2label, dict)
    assert grammar.start == 256
    assert grammar.async_keywords is False

def test_empty_grammar_properties(grammar):
    assert len(grammar.symbol2number) == 0
    assert len(grammar.number2symbol) == 0
    assert len(grammar.states) == 0
    assert len(grammar.dfas) == 0
    assert len(grammar.keywords) == 0
    assert len(grammar.tokens) == 0
    assert len(grammar.symbol2label) == 0
