# file: pypara/exchange.py:81-93
# asked: {"lines": [81, 93], "branches": []}
# gained: {"lines": [81, 93], "branches": []}

import pytest
import datetime
from decimal import Decimal
from pypara.currencies import Currencies
from pypara.exchange import FXRate

@pytest.fixture
def setup_fxrate(monkeypatch):
    # Mocking Currencies for the test
    mock_currencies = {
        "EUR": "Euro",
        "USD": "US Dollar"
    }
    monkeypatch.setattr(Currencies, "__getitem__", lambda key: mock_currencies[key])
    return FXRate(Currencies["EUR"], Currencies["USD"], datetime.date.today(), Decimal("2"))

def test_invert_fxrate(setup_fxrate):
    nrate = setup_fxrate
    rrate = FXRate(Currencies["USD"], Currencies["EUR"], nrate[2], Decimal("0.5"))
    
    # Test the inversion
    inverted_rate = ~nrate
    assert inverted_rate == rrate
    assert inverted_rate[3] == Decimal("0.5")  # Check the inverted rate value
    assert inverted_rate[0] == Currencies["USD"]  # Check the inverted currency
    assert inverted_rate[1] == Currencies["EUR"]  # Check the inverted currency
