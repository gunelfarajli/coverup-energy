# file: pypara/accounting/ledger.py:92-97
# asked: {"lines": [97], "branches": []}
# gained: {"lines": [97], "branches": []}

import pytest
from pypara.accounting.ledger import LedgerEntry
from pypara.commons.numbers import Amount
from unittest.mock import Mock

@pytest.fixture
def ledger_entry_debit():
    mock_posting = Mock()
    mock_posting.amount = Amount(100)  # Assuming Amount can be initialized like this
    mock_posting.is_debit = True
    return LedgerEntry(ledger=Mock(), posting=mock_posting, balance=Mock())

@pytest.fixture
def ledger_entry_credit():
    mock_posting = Mock()
    mock_posting.amount = Amount(100)  # Assuming Amount can be initialized like this
    mock_posting.is_debit = False
    return LedgerEntry(ledger=Mock(), posting=mock_posting, balance=Mock())

def test_debit_property_returns_amount_when_is_debit(ledger_entry_debit):
    assert ledger_entry_debit.debit == ledger_entry_debit.posting.amount

def test_debit_property_returns_none_when_not_debit(ledger_entry_credit):
    assert ledger_entry_credit.debit is None
