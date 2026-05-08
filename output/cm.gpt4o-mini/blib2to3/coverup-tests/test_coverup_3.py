# file: src/blib2to3/pgen2/grammar.py:129-147
# asked: {"lines": [129, 133, 134, 142, 143, 144, 145, 146, 147], "branches": [[134, 142], [134, 143]]}
# gained: {"lines": [129, 133, 134, 142, 143, 144, 145, 146, 147], "branches": [[134, 142], [134, 143]]}

import pytest
from blib2to3.pgen2.grammar import Grammar

class TestGrammar:
    @pytest.fixture
    def setup_grammar(self, monkeypatch):
        # Create a mock Grammar instance with necessary attributes
        grammar = Grammar()
        grammar.symbol2number = {'a': 1, 'b': 2}
        grammar.number2symbol = {1: 'a', 2: 'b'}
        grammar.dfas = {}
        grammar.keywords = ['if', 'else']
        grammar.tokens = ['TOKEN1', 'TOKEN2']
        grammar.symbol2label = {'label1': 1}
        grammar.labels = ['label1', 'label2']
        grammar.states = ['state1', 'state2']
        grammar.start = 'start_state'
        grammar.async_keywords = ['async', 'await']
        
        # Use monkeypatch to replace the original instance with the mock
        monkeypatch.setattr(Grammar, '__init__', lambda self: None)
        return grammar

    def test_copy_grammar(self, setup_grammar):
        original_grammar = setup_grammar
        copied_grammar = original_grammar.copy()

        # Assertions to verify the copied grammar has the same attributes
        assert copied_grammar.symbol2number == original_grammar.symbol2number
        assert copied_grammar.number2symbol == original_grammar.number2symbol
        assert copied_grammar.dfas == original_grammar.dfas
        assert copied_grammar.keywords == original_grammar.keywords
        assert copied_grammar.tokens == original_grammar.tokens
        assert copied_grammar.symbol2label == original_grammar.symbol2label
        assert copied_grammar.labels == original_grammar.labels
        assert copied_grammar.states == original_grammar.states
        assert copied_grammar.start == original_grammar.start
        assert copied_grammar.async_keywords == original_grammar.async_keywords

        # Ensure that the copied grammar is a different instance
        assert copied_grammar is not original_grammar
