# file: pypara/accounting/ledger.py:50-55
# asked: {"lines": [55], "branches": []}
# gained: {"lines": [55], "branches": []}

import datetime
import pytest
from unittest.mock import MagicMock
from pypara.accounting.journaling import Posting
from pypara.accounting.ledger import LedgerEntry

@pytest.fixture
def mock_posting():
    return Posting(
        journal=MagicMock(),
        date=datetime.date(2023, 1, 1),
        account=MagicMock(),
        direction=MagicMock(),
        amount=MagicMock()
    )

def test_ledger_entry_date(mock_posting):
    ledger_entry = LedgerEntry(ledger=MagicMock(), posting=mock_posting, balance=MagicMock())
    assert ledger_entry.date == mock_posting.date

def test_ledger_entry_date_with_different_date():
    posting = Posting(
        journal=MagicMock(),
        date=datetime.date(2023, 2, 1),
        account=MagicMock(),
        direction=MagicMock(),
        amount=MagicMock()
    )
    ledger_entry = LedgerEntry(ledger=MagicMock(), posting=posting, balance=MagicMock())
    assert ledger_entry.date == posting.date
