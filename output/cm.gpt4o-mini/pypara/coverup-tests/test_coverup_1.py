# file: pypara/accounting/ledger.py:85-90
# asked: {"lines": [85, 86, 90], "branches": []}
# gained: {"lines": [85, 86, 90], "branches": []}

import pytest
from unittest.mock import MagicMock
from pypara.accounting.journaling import Posting
from pypara.accounting.ledger import LedgerEntry

@pytest.fixture
def mock_posting_credit():
    posting = MagicMock(spec=Posting)
    posting.is_credit = True
    return posting

@pytest.fixture
def mock_posting_debit():
    posting = MagicMock(spec=Posting)
    posting.is_credit = False
    return posting

@pytest.fixture
def ledger_entry_credit(mock_posting_credit):
    return LedgerEntry(ledger=MagicMock(), posting=mock_posting_credit, balance=MagicMock())

@pytest.fixture
def ledger_entry_debit(mock_posting_debit):
    return LedgerEntry(ledger=MagicMock(), posting=mock_posting_debit, balance=MagicMock())

def test_is_credit_true(ledger_entry_credit):
    assert ledger_entry_credit.is_credit is True

def test_is_credit_false(ledger_entry_debit):
    assert ledger_entry_debit.is_credit is False
