import pytest
from loan import monthly_payment, schedule


def test_known_payment():
    assert monthly_payment(200_000, 0.05, 30) == pytest.approx(1073.64, abs=0.01)


def test_balance_ends_at_zero():
    rows = list(schedule(200_000, 0.05, 30))
    assert rows[-1][4] == pytest.approx(0, abs=0.01)


def test_zero_interest():
    assert monthly_payment(12_000, 0, 1) == 1000
