# pip install pytest

# pytest sam znajduje testy w plikach, ktorych nazwa zaczyna sie od test_, np. test_kalkulator.py.
# Po prefiksie test_ dajemy nazwe sprawdzanego modulu, wtedy od razu widac, co testuje dany plik.
# Funkcje testowe w tym pliku tez musza zaczynac sie od test_, inaczej pytest je pominie.

def dodaj(a, b):
    return a + b

def podziel(a, b):
    if b == 0:
        raise ValueError("Nie dzielimy przez zero")
    return a / b
