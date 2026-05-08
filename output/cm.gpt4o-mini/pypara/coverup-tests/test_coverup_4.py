# file: pypara/accounting/ledger.py:78-83
# asked: {"lines": [83], "branches": []}
# gained: {"lines": [83], "branches": []}

import pytest
from datetime import date
from pypara.accounting.journaling import Posting
from pypara.accounting.accounts import Account
from pypara.commons.numbers import Amount, Quantity
from pypara.accounting.ledger import LedgerEntry

@pytest.fixture
def setup_debit_entry(mocker):
    account = mocker.Mock(spec=Account)
    posting = mocker.Mock(spec=Posting)
    posting.is_debit = True
    posting.amount = Amount(100)
    ledger_entry = LedgerEntry(ledger=mocker.Mock(), posting=posting, balance=Quantity(100))
    return ledger_entry

@pytest.fixture
def setup_credit_entry(mocker):
    account = mocker.Mock(spec=Account)
    posting = mocker.Mock(spec=Posting)
    posting.is_debit = False
    posting.amount = Amount(100)
    ledger_entry = LedgerEntry(ledger=mocker.Mock(), posting=posting, balance=Quantity(100))
    return ledger_entry

def test_is_debit_true(setup_debit_entry):
    ledger_entry = setup_debit_entry
    assert ledger_entry.is_debit is True

def test_is_debit_false(setup_credit_entry):
    ledger_entry = setup_credit_entry
    assert ledger_entry.is_debit is False
