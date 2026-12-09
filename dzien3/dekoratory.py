# Trzeci dzien

# ==============================================================================
# 7. DEKORATORY
# ==============================================================================

# ------------------------------------------------------------------------------
# 7.1 Zasada dzialania
# ------------------------------------------------------------------------------

def moj_dekorator(funkcja):
    def wrapper():
        print('Przed wywolaniem funkcji')
        funkcja()
        print('Po wywolaniu funkcji')
    return wrapper

def przywitaj():
    print('Czesc!')

# reczne udekorowanie
przywitaj = moj_dekorator(przywitaj)
przywitaj()

# Przed wywolaniem funkcji
# Czesc!
# Po wywolaniu funkcji

@moj_dekorator
def przywitaj():
    print('Czesc!')

przywitaj()

# Przed wywolaniem funkcji
# Czesc!
# Po wywolaniu funkcji

# *args **kwargs
# Dekorator z argumentami funkcji

import functools

def loguj(funkcja):
    @functools.wraps(funkcja)                   # kopiuje do wrappera nazwe, docstring i inne dane oryginalnej funkcji
    def wrapper(*args,**kwargs):
        print(f'Wywoluje {funkcja.__name__} z {args}, {kwargs}')
        wynik = funkcja(*args,**kwargs)
        print(f'Wynik: {wynik}')
        return wynik
    return wrapper

@loguj
def dodaj(a,b):
    return a + b

dodaj(3,7)

# Wywoluje dodaj z (3, 7), {}
# Wynik: 10

# Pulapka wrapper bez return

def loguj(funkcja):
    def wrapper(*args,**kwargs):
        print(f'Wywoluje...')
        funkcja(*args,**kwargs)
    return wrapper

@loguj
def dodaj(a,b):
    return a + b

print(dodaj(2,3))

# Wywoluje...
# None

# Pulapka brak '@functools.wraps(funkcja)'
print(dodaj.__name__)                           # wrapper

# Dekorator z argumentem

# dekorator powtorz wywoluje funkcje tyle razy, ile podamy w argumencie
def powtorz(n):
    def dekorator(funkcja):
        def wrapper(*args,**kwargs):
            wynik = None                        # bez tego powtorz(0) da UnboundLocalError, bo petla sie nie wykona
            for _ in range(n):                  # _ gdy nie uzywamy zmiennej petli
                wynik = funkcja(*args,**kwargs)
            return wynik                        # wrapper musi zwrocic wynik funkcji, inaczej print(hej()) wypisze None; return wrapper nizej zostaje
        return wrapper
    return dekorator

@powtorz(3)
def hej():
    print('hej')

hej()

# hej
# hej
# hej

def hej():
    print('hej')

dekorator = powtorz(3)
hej = dekorator(hej)
hej()

# hej
# hej
# hej

# Kilka dekoratorow do jednej funkcji

def pogrub(funkcja):
    def wrapper():
        return '<b>' + funkcja() + "</b>"
    return wrapper

def kursywa(funkcja):
    def wrapper():
        return '<i>' + funkcja() + "</i>"
    return wrapper

@pogrub                                         # nakladany jako drugi, owija wynik kursywy (zewnetrzny)
@kursywa                                        # nakladany jako pierwszy, bo najblizej funkcji (wewnetrzny)
def tekst():
    return 'hej'

print(tekst())                                  # <b><i>hej</i></b>

# ##############################################################################
# ###  ZADANIA 7.1                                                           ###
# ##############################################################################

# 7.1.1: Napisz dekorator ramka, który przed i po wywołaniu funkcji
# wypisuje linię =====. Użyj go na funkcji wypisującej Raport gotowy.

def ramka(funkcja):
    def wrapper():
        print("=====")
        funkcja()
        print("=====")
    return wrapper

@ramka
def tekst():
    print("Raport gotowy")

tekst()

# =====
# Raport gotowy
# =====

# 7.1.2: print(pomnoz(3, 4)) wypisuje None zamiast 12. Znajdź błąd w dekoratorze i popraw.

# kod z zadania (z bledem: wrapper nie ma return, wiec zwraca None)
"""
def cicho(funkcja):
    def wrapper(*args, **kwargs):
        funkcja(*args, **kwargs)
    return wrapper

@cicho
def pomnoz(a, b):
    return a * b
"""

# poprawione: wrapper zwraca wynik funkcji
def cicho(funkcja):
    @functools.wraps(funkcja)
    def wrapper(*args, **kwargs):
        wynik = funkcja(*args, **kwargs)
        return wynik
    return wrapper

@cicho
def pomnoz(a, b):
    return a * b

print(pomnoz(3, 4))                             # 12

# 7.1.3: Napisz dekorator z argumentem @prefiks(tekst), który dokleja tekst na
# początek napisu zwracanego przez funkcję. @prefiks(">> ") na funkcji zwracającej
# "start" ma dać >> start.

def prefiks(tekst):
    def dekorator(funkcja):
        def wrapper():
            return tekst + funkcja()
        return wrapper
    return dekorator

@prefiks(">> ")
def start():
    return "start"

print(start())                                  # >> start

# ------------------------------------------------------------------------------
# 7.2 Dekorator jako wzorzec projektowy
# ------------------------------------------------------------------------------

# Dodaje funkcjonalnosci dynamiczne BEZ MODYFIKACJI ORYGINALNEGO OBIEKTU

import functools
import time

def zmierz_czas(funkcja):
    @functools.wraps(funkcja)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        wynik = funkcja(*args, **kwargs)
        czas = time.perf_counter() - start
        print(f"{funkcja.__name__} trwala {czas:.4f} s")
        return wynik
    return wrapper

@zmierz_czas
def wolna_funkcja():
    time.sleep(1)
    return 'gotowe'

wolna_funkcja()                                 # wolna_funkcja trwala 1.0003 s

# Dekorator pamietliwy
# przechowuje ostatni wynik w atrybucie wrappera

import functools

def zapamietaj_ostatni(funkcja):
    @functools.wraps(funkcja)
    def wrapper(*args, **kwargs):
        wynik = funkcja(*args, **kwargs)
        wrapper.ostatni_wynik = wynik           # zapisujemy wynik w atrybucie
        return wynik
    wrapper.ostatni_wynik = None                # wartosc startowa; bez niej odczyt kwadrat.ostatni_wynik przed pierwszym wywolaniem da AttributeError
    return wrapper

@zapamietaj_ostatni
def kwadrat(x):
    return x * x

print(kwadrat.ostatni_wynik)                    # None
kwadrat(3)
kwadrat(5)
print(kwadrat.ostatni_wynik)                    # 25

# Pulapka

import functools

def zapamietaj_ostatni(funkcja):
    @functools.wraps(funkcja)
    # wrapper.ostatni_wynik = None # nie stawiac przed definiowaniem funkcji
    # uwaga: odkomentowana w tym miejscu da SyntaxError (miedzy dekoratorem a def nie moze byc kodu),
    # a postawiona nad @functools.wraps da UnboundLocalError, bo wrapper jeszcze nie istnieje
    def wrapper(*args, **kwargs):
        wynik = funkcja(*args, **kwargs)
        wrapper.ostatni_wynik = wynik
        return wynik
    return wrapper

# ##############################################################################
# ###  ZADANIA 7.2                                                           ###
# ##############################################################################

# 7.2.1: Napisz dekorator licz_wywolania, który zlicza, ile razy wywołano funkcję.
# Licznik trzymaj jako atrybut wrappera (wrapper.licznik). Po trzech wywołaniach ma wynosić 3.

def licz_wywolania(funkcja):
    @functools.wraps(funkcja)
    def wrapper():                              # nie przyjmuje argumentow, tylko funkcje bez parametrow
        wrapper.licznik += 1
        return funkcja()

    wrapper.licznik = 0
    return wrapper

@licz_wywolania
def test():
    print("Funkcja została wywołana")

test()
test()
test()

# Funkcja została wywołana
# Funkcja została wywołana
# Funkcja została wywołana

print(test.licznik)                             # 3

# 7.2.2: Na górze pliku masz zmienną zalogowany = "admin". Napisz dekorator tylko_admin,
# który wywołuje funkcję tylko wtedy, gdy zalogowany to "admin". W przeciwnym razie wypisuje
# Brak dostępu i zwraca None. Sprawdź go na funkcji usun_konto(login), która zwraca napis Usunięto konto ....

# Oczekiwany wynik:

# print(usun_konto("ola"))     # Usunięto konto ola

# zalogowany = "ala"
# print(usun_konto("ola"))     # Brak dostępu / None

# 1 Sposob
# *******************************************************

zalogowany = "admin"

def tylko_admin(funkcja):
    def wrapper(login):                         # przyjmuje tylko jeden argument (login)
        if zalogowany == "admin":
            return funkcja(login)
        else:
            print("Brak dostępu")
            return None
    return wrapper

@tylko_admin
def usun_konto(login):
    return f"Usunięto konto {login}"

print(usun_konto("ola"))                        # Usunięto konto ola

zalogowany = "ala"
print(usun_konto("ola"))                        # Brak dostępu, potem None

zalogowany = "admin"

# 2 Sposob (7.2.1 i 7.2.2 razem, wersja z *args i **kwargs)
# *******************************************************

"""
def licz_wywolania(funkcja):
    def wrapper(*args, **kwargs):               # przyjmuje dowolne argumenty
        wrapper.licznik += 1
        return funkcja(*args, **kwargs)
    wrapper.licznik = 0
    return wrapper

def tylko_admin(funkcja):
    def wrapper(*args, **kwargs):               # przyjmuje dowolne argumenty
        if zalogowany == "admin":
            return funkcja(*args, **kwargs)
        else:
            print("Brak dostępu")
            return None
    return wrapper

@licz_wywolania
def przywitaj():
    print("Witaj!")

@tylko_admin
def usun_konto(login):
    return f"Usunięto konto {login}"

# Test 7.2.1
przywitaj()
przywitaj()
przywitaj()
print("Liczba wywołań:", przywitaj.licznik)

print(usun_konto("ewa"))
zalogowany = "ala"
print(usun_konto("ola"))
"""

# ------------------------------------------------------------------------------
# 7.3 Dekoratory funkcji
# ------------------------------------------------------------------------------

# @property, @saldo.setter                      # 5. obiektowosc
# @abstractmethod                               # 5. obiektowosc
# @lru_cache / @functools.cache                 # 3. funkcje
# @functools.wraps(funkcja)                     # 7. dekoratory
# Django @login_required, @group_required

# @classmethod / @staticmethod
class Osoba:
    def __init__(self,imie, wiek):
        self.imie = imie
        self.wiek = wiek

    @staticmethod
    def czy_pelnoletni(wiek):
        return wiek >= 18

    @classmethod
    def z_napisu(cls, napis):
        imie, wiek = napis.split(";")
        return cls(imie, int(wiek))

print(Osoba.czy_pelnoletni(17))                 # False
ala = Osoba.z_napisu("Ala;30")
print(ala.imie, ala.wiek)                       # Ala 30

# ##############################################################################
# ###  ZADANIA 7.3                                                           ###
# ##############################################################################

# 7.3.1: Napisz klasę Data(rok, miesiac, dzien) z @classmethod z_napisu("2026-10-19") oraz
# @staticmethod czy_przestepny(rok) (podzielny przez 4 i nie przez 100, albo podzielny przez 400).
# Sprawdź oba.

class Data:
    def __init__(self, rok, miesiac, dzien):
        self.rok = rok
        self.miesiac = miesiac
        self.dzien = dzien

    @classmethod
    def z_napisu(cls, napis):
        rok, miesiac, dzien = napis.split("-")
        return cls(int(rok), int(miesiac), int(dzien))

    @staticmethod
    def czy_przestepny(rok):
        return (rok % 4 == 0 and rok % 100 != 0) or rok % 400 == 0

data = Data.z_napisu("2026-10-19")
print(data.rok, data.miesiac, data.dzien)       # 2026 10 19
print(Data.czy_przestepny(2026))                # False
print(Data.czy_przestepny(2024))                # True
print(Data.czy_przestepny(1900))                # False, podzielny przez 100, ale nie przez 400
print(Data.czy_przestepny(2000))                # True, podzielny przez 400
