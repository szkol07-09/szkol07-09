from kalkulator import dodaj,podziel
import pytest

def test_dodaj():
    assert dodaj(2, 3) == 5
    assert dodaj(-1, 1) == 0

def test_dodaj_stringi():
    assert dodaj("a","b") == "ab"

def test_podziel():
    assert podziel(10, 2) == 5

def test_podziel_przez_zero():
    with pytest.raises(ValueError):
        podziel(10, 0)

def test_podziel_komunikat():
    with pytest.raises(ValueError, match='przez zero'):
        podziel(10, 0)

# celowo zly test, zeby zobaczyc jak pytest pokazuje blad
def test_zly():
    assert dodaj(2, 2) == 5

# pulapka z floatem
# 0.1 + 0.2 daje 0.30000000000000004, wiec ten test nie przejdzie

# def test_float():
#     assert dodaj(0.1, 0.2) == 0.3

def test_float_ok():
    assert dodaj(0.1, 0.2) == pytest.approx(0.3)

# parametryzacja

@pytest.mark.parametrize("a, b, oczekiwany", [
        (2, 3, 5),
        (0, 0, 0),
        (5, 3, 8),
        (100, 200, 300),
])
def test_dodaj_wiele(a, b, oczekiwany):
    assert dodaj(a, b) == oczekiwany

# wywolanie w wierszu polecen
# pytest
# pytest -v
# pytest test_konto.py --> tylko testy z konkretnego pliku
# pytest -k podziel
# pytest -x --> zatrzymuje na pierwszym przegranym tescie

# pip install pytest-cov

# pytest --cov=kalkulator --> jaki procent linii kodu zostal wykonany w testach
# pytest --cov=kalkulator --cov-report=term-missing
# pytest --cov=kalkulator --cov-report=html

# 11.1.1: Napisz w pliku parzystosc.py funkcję czy_parzysta(n), która zwraca True
# dla liczb parzystych i False dla nieparzystych. W pliku test_parzystosc.py
# napisz testy sprawdzające kilka przypadków: liczby parzyste, nieparzyste i zero.
# Na koniec dopisz jeden test, który celowo nie przejdzie,
# uruchom pytest i odczytaj z wyniku, co porównał pytest i dlaczego test padł.
