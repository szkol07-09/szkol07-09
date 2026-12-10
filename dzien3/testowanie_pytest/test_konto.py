# Fixture

import pytest
from konto import Konto

@pytest.fixture
def konto():
    return Konto(100)

def test_wplata(konto):
    konto.wplac(50)
    assert konto.saldo == 150

def test_saldo_startowe(konto):
    assert konto.saldo == 100