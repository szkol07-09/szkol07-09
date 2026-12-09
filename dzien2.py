# Drugi dzien

# ==============================================================================
# 4. GENERATORY
# ==============================================================================

# ------------------------------------------------------------------------------
# 4.1 yield i podstawy generatorow
# ------------------------------------------------------------------------------

# Generator to specjalna funkcja, ktora produkuje wartosci na zadanie (leniwie)
# zamiast return uzywa yield: oddaje wartosc i zatrzymuje sie w tym miejscu do nastepnego next()

def prosty_generator():
    print('Start')
    yield 1
    print('po pierwszym yieldzie')
    yield 2
    print('po drugim yieldzie')
    yield 3

gen = prosty_generator()                    # nic sie jeszcze nie wykonuje
print(next(gen))                            # Start, potem 1
print(next(gen))                            # po pierwszym yieldzie, potem 2
print(next(gen))                            # po drugim yieldzie, potem 3
# print(next(gen))                          # StopIteration

# iteracja przez generator petla for (for sam wola next() i sam lapie StopIteration)
for wartosc in prosty_generator():
    print(wartosc)

# Start
# 1
# po pierwszym yieldzie
# 2
# po drugim yieldzie
# 3

# Generator vs lista
# roznica w pamieci

# lista, wszystko w pamieci w jednym momencie
lista = [x**2 for x in range(1000000)]

# generator, produkuje po jednym (nawiasy okragle)
gen = (x**2 for x in range(1000000))

import sys
print(sys.getsizeof(lista))                 # 8448728   (w bajtach, zalezy od wersji Pythona)
print(sys.getsizeof(gen))                   # 200       generator nie trzyma wartosci, tylko przepis
# getsizeof liczy sama liste (odnosniki), bez liczb w srodku, wiec lista zajmuje w praktyce kilka razy wiecej

# sum, max, min przyjmuja generator wprost, bez budowania calej listy w pamieci
print(sum(x**2 for x in range(1000000)))    # 333332833333500000

# Pulapka: generator sie zuzywa
gen = (x * 2 for x in range(3))
print(list(gen))                            # [0, 2, 4]
print(list(gen))                            # []  drugi raz nic nie zostalo

# Pulapka: generator nie ma len() ani indeksow
gen = (x * 2 for x in range(3))
# len(gen)                                  # TypeError: object of type 'generator' has no len()
# gen[0]                                    # TypeError: 'generator' object is not subscriptable

# ##############################################################################
# ###  ZADANIA 4.1                                                           ###
# ##############################################################################

# 4.1.1: Napisz generator z_wielkiej(imiona), który zwraca
# kolejne imiona zaczynające się wielką literą. Sprawdź na ["ala", "OLA", "eWa"].

# 1 Sposob
# *******************************************************

def z_wielkiej(imiona):
    for imie in imiona:
        yield imie.capitalize()

imiona = ["ala", "OLA", "eWa"]
print(list(z_wielkiej(imiona)))             # ['Ala', 'Ola', 'Ewa']

# 2 Sposob
# *******************************************************

def z_wielkiej(imiona):
    for imie in imiona:
        yield imie.capitalize()

imiona = ["ala", "OLA", "eWa"]
for imie in z_wielkiej(imiona):
    print(imie)
# Ala
# Ola
# Ewa

# 4.1.2: Napisz generator odliczanie(n), który zwraca liczby od n w dół do 1, a
# na końcu napis "Start!". Sprawdź dla n = 3.

# 1 Sposob
# *******************************************************

# petla while
# BLAD: "Start!" jest wypisywane przez print, a nie zwracane przez yield,
# wiec nie ma go w wyniku generatora (do tego nazwa obliczenie zamiast odliczanie)
def obliczenie(n):
    while n > 0:
        yield n
        n -= 1
    print("Start!")

print(list(obliczenie(3)))
# Start!
# [3, 2, 1]

# 2 Sposob
# *******************************************************

# petla for
# BLAD: ten sam co wyzej, print("Start!") zamiast yield "Start!"
def obliczenie(n):
    for i in range(n, 0, -1):
        yield i
    print("Start!")

for i in obliczenie(3):
    print(i)
# 3
# 2
# 1
# Start!

# poprawnie:
def odliczanie(n):
    for i in range(n, 0, -1):
        yield i
    yield "Start!"

print(list(odliczanie(3)))                  # [3, 2, 1, 'Start!']

# ------------------------------------------------------------------------------
# 4.2 Generatory skonczone
# ------------------------------------------------------------------------------

def parzyste_do(limit):
    n = 0
    while n <= limit:
        yield n
        n += 2

for liczba in parzyste_do(10):
    print(liczba)
# 0
# 2
# 4
# 6
# 8
# 10

# generator skonczony mozna zamienic na liste (na nieskonczonych nie probowac)
print(list(parzyste_do(10)))                # [0, 2, 4, 6, 8, 10]

# czytanie pliku linia po linii, w pamieci jest zawsze tylko jedna linia
def czytaj_linie(sciezka):
    with open(sciezka, encoding='utf-8') as plik:
        for linia in plik:
            yield linia.strip()

# for linia in czytaj_linie('dane.txt'):
#     print(linia)

# return w generatorze konczy go wczesniej
def do_pustej_linii(linie):
    for linia in linie:
        if not linia:
            return                          # konczy generator, dalsze elementy sa pomijane
        yield linia

print(list(do_pustej_linii(['a','b','','c'])))  # ['a', 'b']

# yield from oddaje po kolei wszystkie elementy kolekcji
def wszystkie(*kolekcje):
    for kolekcja in kolekcje:
        yield from kolekcja                 # zamiast: for x in kolekcja: yield x

print(list(wszystkie([1,2],(3,),"ab")))     # [1, 2, 3, 'a', 'b']

# ##############################################################################
# ###  ZADANIA 4.2                                                           ###
# ##############################################################################

# 4.2.1: Masz zamówienia w formacie "produkt;cena": ["kawa;18.99", "herbata;9.50", "", "sok;6.20", "woda;2.50"].
# Zbuduj łańcuch generatorów: pomiń puste linie, wyciągnij ceny jako float, zostaw tylko droższe niż 5 zł i policz ich sumę.

# 1 Sposob
# *******************************************************

zamowienia = ["kawa;18.99", "herbata;9.50", "", "sok;6.20", "woda;2.50"]

niepuste = (z for z in zamowienia if z)
ceny = (float(z.split(';')[1]) for z in niepuste)
drogie = (c for c in ceny if c > 5)
print(sum(drogie))                          # 34.69

# 2 Sposob
# *******************************************************

# Uwaga: dziala, ale to jeden generator, a nie lancuch kilku generatorow, o ktory prosi zadanie
def zamow(lista):
    for elem in lista:
        if len(elem) > 0:
            cena = float(elem.split(";")[1])
            if cena > 5:
                yield cena

gen = zamow(["kawa;18.99", "herbata;9.50", "", "sok;6.20", "woda;2.50"])
print(sum(gen))                             # 34.69

# 4.2.2: Napisz generator do_stopu(slowa), który zwraca słowa wielkimi literami, ale kończy działanie na słowie "STOP"
# (samego "STOP" nie zwraca). Sprawdź na ["ala", "ma", "STOP", "kota"]. Podpowiedź: wielkie litery daje metoda upper(),
# np. "ala".upper() --> "ALA".

# 1 Sposob
# *******************************************************

def do_stopu(slowa):
    for slowo in slowa:
        if slowo == "STOP":
            break
        yield slowo.upper()

slowa = ["ala", "ma", "STOP", "kota"]
for slowo in do_stopu(slowa):
    print(slowo)
# ALA
# MA

# 2 Sposob
# *******************************************************

def do_stopu(slowa):
    for s in slowa:
        if s == "STOP":
            return
        else:
            yield s.upper()

print(list(do_stopu(["ala", "ma", "STOP", "kota"])))    # ['ALA', 'MA']

# 3 Sposob
# *******************************************************

# BLAD: continue tylko pomija "STOP" i idzie dalej, wiec zwraca tez "KOTA" stojace po STOP
# zeby zakonczyc generator, potrzebny jest break albo return
def do_stopu(slowa):
    for slowo in slowa:
        if slowo == 'STOP':
            continue
        yield slowo.upper()

print(list(do_stopu(["ala", "ma", "STOP", "kota"])))    # ['ALA', 'MA', 'KOTA']

# 4.2.3: Napisz generator wszystkie_produkty(*koszyki), który za pomocą yield from zwraca po kolei produkty ze wszystkich
# przekazanych koszyków (list).

def wszystkie_produkty(*koszyki):
    for k in koszyki:
        yield from k

koszyk1 = ["kawa", "herbata"]
koszyk2 = ["sok"]
koszyk3 = ["woda", "mleko"]

for produkt in wszystkie_produkty(koszyk1, koszyk2, koszyk3):
    print(produkt)
# kawa
# herbata
# sok
# woda
# mleko

# ------------------------------------------------------------------------------
# 4.3 Generatory nieskonczone
# ------------------------------------------------------------------------------

# taki generator produkuje nam wartosci w nieskonczonosc (while True)

def liczby_naturalne():
    n = 1
    while True:
        yield n
        n += 1

gen = liczby_naturalne()
print(next(gen))                            # 1
print(next(gen))                            # 2
print(next(gen))                            # 3
print(next(gen))                            # 4

# bezpieczne pobranie pierwszych N wartosci
from itertools import islice
pierwsze_5 = list(islice(liczby_naturalne(), 5))
print(pierwsze_5)                           # [1, 2, 3, 4, 5]

# petla z break, czesty sposob pracy z nieskonczonym generatorem
for n in liczby_naturalne():
    if n * n > 50:
        break
    print(n)
# 1
# 2
# 3
# 4
# 5
# 6
# 7

# gotowe nieskonczone generatory (itertools)
from itertools import count, cycle

numery = count(100)                         # liczy od 100 w gore
print(next(numery), next(numery))           # 100 101

dyzur = cycle(['Ala','Ola','Ela'])          # krazy po liscie w kolko
for dzien in ['pon','wt','sr','czw','pt']:
    print(dzien, next(dyzur))
# pon Ala
# wt Ola
# sr Ela
# czw Ala
# pt Ola

# Pulapka
# na generatorach nieskonczonych NIE WOLNO uzywac list() bez zabezpieczenia
# print(list(liczby_naturalne()))           # program sie zawiesi i bedzie zjadal pamiec, az go zabijesz

# ##############################################################################
# ###  ZADANIA 4.3                                                           ###
# ##############################################################################

# 4.3.1: Napisz nieskończony generator potegi_dwojki(), który zwraca 1, 2, 4, 8, 16... Pobierz pierwsze 10 wartości.

# 1 Sposob
# *******************************************************

def potegi_dwojki():
    n = 1
    while True:
        yield n
        n *= 2

gen = potegi_dwojki()
for i in range(10):
    print(next(gen))
# 1
# 2
# 4
# 8
# 16
# 32
# 64
# 128
# 256
# 512

# 2 Sposob
# *******************************************************

# BLAD: n**2 to kwadraty kolejnych liczb (1, 4, 9, 16...), a nie potegi dwojki
# poprawnie: yield 2**n, a n zaczyna od 0
def potegi_dwojki():
    n = 1
    while True:
        yield n**2
        n += 1

wynik = list(islice(potegi_dwojki(), 10))
print(wynik)                                # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# 4.3.2: Napisz nieskończony generator numery_zamowien(prefiks), który zwraca "ZAM-1", "ZAM-2", "ZAM-3", …
# Pobierz z niego pierwsze 3 numery, a potem w pętli z break znajdź pierwszy numer kończący się na 0.

def numery_zamowien(prefiks):
    n = 1
    while True:
        yield f"{prefiks}-{n}"
        n += 1

gen = numery_zamowien("ZAM")
print(list(islice(gen, 3)))                 # ['ZAM-1', 'ZAM-2', 'ZAM-3']

for nr in gen:                              # ten sam generator, wiec zaczyna od ZAM-4
    if nr.endswith("0"):
        print(nr)                           # ZAM-10
        break

# ==============================================================================
# 5. PROGRAMOWANIE OBIEKTOWE (OOP)
# ==============================================================================

# ------------------------------------------------------------------------------
# 5.1 Klasy a instancje
# ------------------------------------------------------------------------------

# klasa to szablon / przepis. Instancja (obiekt) to konkretny egzemplarz stworzony wedlug przepisu klasy

class Pies:                                 # klasa
    pass                                    # pusta klasa na start

burek = Pies()                              # stworzona instancja
azor = Pies()                               # druga niezalezna instancja

print(type(burek))                          # <class '__main__.Pies'>
print(burek is azor)                        # False, dwa rozne obiekty
print(isinstance(burek, Pies))              # True, burek jest instancja klasy Pies

# ------------------------------------------------------------------------------
# 5.2 Atrybuty
# ------------------------------------------------------------------------------

class Pies:
    pass

burek = Pies()
burek.imie = 'Burek'                        # atrybut instancji
burek.wiek = 3
burek.wiek = 6                              # nadpisanie atrybutu
burek.wiel = 6                              # literowka (wiel zamiast wiek), patrz pulapka nizej
print(burek.imie, burek.wiek)               # Burek 6

# Atrybut nalezy do KONKRETNEGO obiektu, drugi pies go nie ma
azor = Pies()
# print(azor.imie)                          # AttributeError: 'Pies' object has no attribute 'imie'

# atrybuty obiektu to zwykly slownik
print(burek.__dict__)                       # {'imie': 'Burek', 'wiek': 6, 'wiel': 6}
# Pulapka: literowka tworzy nowy atrybut, Python nie zglosi bledu, tylko po cichu go doda

# ------------------------------------------------------------------------------
# 5.3 Obiekty jako atrybuty obiektu (kompozycja)
# ------------------------------------------------------------------------------

# atrybutem moze byc inny obiekt

class Silnik:
    pass

class Samochod:
    pass

auto = Samochod()                           # instancja, tworzenie obiektu
auto.marka = 'Toyota'                       # atrybut instancji wpisany na sztywno
auto.silnik = Silnik()                      # obiekt jako atrybut obiektu
auto.silnik.moc = 132
print(auto.silnik.moc)                      # 132, siegamy przez dwie kropki

# Pulapka atrybutu obiektu
auto1 = Samochod()
auto2 = Samochod()

wspolny = Silnik()
auto1.silnik = wspolny
auto2.silnik = wspolny                      # oba auta maja ten sam silnik

auto1.silnik.moc = 200
print(auto2.silnik.moc)                     # 200, zmienilo sie tez auto2
print(auto1.silnik is auto2.silnik)         # True

# ------------------------------------------------------------------------------
# 5.4 Atrybuty domyslne (atrybuty klasy)
# ------------------------------------------------------------------------------

class Pies:
    gatunek = "Canis familiaris"            # atrybut klasy, wspolny dla wszystkich instancji

burek = Pies()
azor = Pies()
print(burek.gatunek, azor.gatunek)          # Canis familiaris Canis familiaris

# edytowanie atrybutu wspolnego dla jednej instancji
burek.gatunek = 'wilk'                      # burek dostaje WLASNY atrybut, klasa sie nie zmienia
print(burek.gatunek, azor.gatunek)          # wilk Canis familiaris

# edytowanie atrybutu wspolnego dla klasy
Pies.gatunek = 'pies domowy'
print(burek.gatunek, azor.gatunek)          # wilk pies domowy   burek ma wlasny, azor bierze z klasy

print(burek.__dict__)                       # {'gatunek': 'wilk'}
print(azor.__dict__)                        # {}

# Pulapka
# edytowanie listy jako atrybutu wspolnego powoduje zmiane dla kazdej instancji
class Pies:
    sztuczki = []

burek = Pies()
azor = Pies()
burek.sztuczki.append('siad')
print(azor.sztuczki)                        # ['siad']
print(burek.__dict__)                       # {}  append zmienil liste klasy, a nie burka
# poprawka jest nizej w 5.8 (lista tworzona w __init__)

# ##############################################################################
# ###  ZADANIA 5.4                                                           ###
# ##############################################################################

# 5.4.1: Utwórz pustą klasę Ksiazka z atrybutami domyślnymi wypozyczalna = True i kara_za_dzien = 0.5. Utwórz dwie książki:
# lalka (tytuł „Lalka”, autor „Prus”) i encyklopedia (tytuł „Encyklopedia PWN”), której nie można wypożyczać.
# Wypisz przy każdej książce, czy można ją wypożyczyć. Potem jedną linijką podnieś karę do 1 zł dla wszystkich
# książek naraz i sprawdź __dict__ encyklopedii: które atrybuty są jej własne, a które bierze z klasy?

# 1 Sposob
# *******************************************************

class Ksiazka:
    wypozyczalna = True
    kara_za_dzien = 0.5

lalka = Ksiazka()
encyklopedia = Ksiazka()

lalka.tytul = "Lalka"
lalka.autor = "Prus"
encyklopedia.tytul = "Encyklopedia PWN"
encyklopedia.wypozyczalna = False

# Uwaga: wypisuje samo True / False, bez tytulu, wiec nie widac, ktora to ksiazka
print(lalka.wypozyczalna)                   # True
print(encyklopedia.wypozyczalna)            # False

Ksiazka.kara_za_dzien = 1

print(encyklopedia.__dict__)                # {'tytul': 'Encyklopedia PWN', 'wypozyczalna': False}
# wlasne: tytul i wypozyczalna, kara_za_dzien nie ma w __dict__, wiec bierze ja z klasy

# 2 Sposob
# *******************************************************

class Ksiazka:
    wypozyczalna = True
    kara_za_dzien = 0.5

ks1 = Ksiazka()
ks1.tytul = "Lalka"
ks1.autor = "Prus"
ks2 = Ksiazka()
ks2.tytul = "Encyklopedia PWN"
ks2.wypozyczalna = False
print(ks1.tytul, ks1.wypozyczalna)          # Lalka True
print(ks2.tytul, ks2.wypozyczalna)          # Encyklopedia PWN False
Ksiazka.kara_za_dzien = 1
print(ks1.kara_za_dzien)                    # 1
print(ks2.kara_za_dzien)                    # 1
print(ks2.__dict__)                         # {'tytul': 'Encyklopedia PWN', 'wypozyczalna': False}

# ------------------------------------------------------------------------------
# 5.5 Metody
# ------------------------------------------------------------------------------

# Metoda to funkcja zdefiniowana w klasie. Pierwszy parametr to zawsze self (ten konkretny obiekt)

class Konto:
    saldo = 0                               # atrybut klasy, wartosc startowa

    def wplac(self, kwota):
        self.saldo += kwota                 # za pierwszym razem czyta saldo z klasy (0), a zapisuje juz jako wlasny atrybut obiektu
        self.pokaz()

    def pokaz(self):
        print(f'Saldo: {self.saldo}zl')

    def wyplac(self, kwota):
        if kwota > self.saldo:
            print('Brak srodkow!')
            return
        self.saldo -= kwota
        self.pokaz()                        # metoda wola inna metode przez self

moje = Konto()
moje.wplac(200)                             # Saldo: 200zl   (wypisuje self.pokaz() z wnetrza wplac)
moje.pokaz()                                # Saldo: 200zl
moje.wyplac(30)                             # Saldo: 170zl
moje.wyplac(500)                            # Brak srodkow!

# Pulapka
# brak self wywali blad przy probie uzycia metody
class Pies:
    def szczekaj():
        print('Hau!')

# Pies().szczekaj()                         # TypeError: Pies.szczekaj() takes 0 positional arguments but 1 was given

# metode wywolujemy z nawiasami, bez nawiasow dostajemy sam obiekt metody
# print(moje.pokaz)                         # <bound method Konto.pokaz of <__main__.Konto object at 0x771e18a91400>>
moje.pokaz()                                # Saldo: 170zl

# ##############################################################################
# ###  ZADANIA 5.5                                                           ###
# ##############################################################################

# 5.5.1: Napisz klasę Prostokat z metodami pole(), obwod() i opis(). Boki a i b ustaw obiektowi z zewnątrz.
# Metoda opis() ma korzystać z dwóch pozostałych i zwracać Prostokąt 3x4: pole 12, obwód 14.

# BLAD: boki a i b sa przekazywane jako argumenty kazdej metody, a mialy byc atrybutami
# obiektu ustawionymi z zewnatrz (prost.a = 3), do tego opis() wypisuje zamiast zwracac
class Prostokat:

    def pole(self, a, b):
        return a*b

    def obwod(self, a, b):
        return 2*(a+b)

    def opis(self, a, b):
        print(f"Prostokąt {a}x{b}: pole {self.pole(a,b)}, obwód {self.obwod(a,b)}.")

prost = Prostokat()
prost.opis(3, 4)                            # Prostokąt 3x4: pole 12, obwód 14.

# poprawnie:
class Prostokat:

    def pole(self):
        return self.a * self.b

    def obwod(self):
        return 2 * (self.a + self.b)

    def opis(self):
        return f"Prostokat {self.a}x{self.b}: pole {self.pole()}, obwod {self.obwod()}"

prost = Prostokat()
prost.a = 3
prost.b = 4
print(prost.opis())                         # Prostokat 3x4: pole 12, obwod 14

# 5.5.2: Napisz klasę Termometr z metodami na_fahrenheit(), czy_upal() i opis(). Temperaturę celsjusz ustaw obiektowi z zewnątrz.
# na_fahrenheit() przelicza według wzoru C * 9 / 5 + 32, czy_upal() zwraca True od 30°C w górę, a opis()
# korzysta z obu pozostałych i zwraca np. 25°C = 77.0°F, bez upału. Sprawdź dla 25 i dla 32 stopni.

class Termometr:

    def na_fahrenheit(self):
        return self.celsjusz * 9 / 5 + 32

    def czy_upal(self):
        return self.celsjusz >= 30

    def opis(self):
        upal = "upal!" if self.czy_upal() else 'bez upalu'
        return f"{self.celsjusz}C = {self.na_fahrenheit()} F, {upal}"

# Uwaga: format rozni sie od zadania: brak znaku stopnia przy C i F,
# spacja przed F, a "upalu" bez polskich liter
t = Termometr()
t.celsjusz = 25
print(t.opis())                             # 25C = 77.0 F, bez upalu

t.celsjusz = 32
print(t.opis())                             # 32C = 89.6 F, upal!

# ------------------------------------------------------------------------------
# 5.6 Dlaczego metody sa lepsze niz zewnetrzne funkcje?
# ------------------------------------------------------------------------------

# * czytelnosc: konto.wyplac(30) zamiast wyplac(konto, 30)
# * hermetyzacja: dane i logika trzymane sa razem w jednym miejscu
# * bezpieczenstwo: przez metody mozemy kontrolowac dostep do danych
# * uzycie: na kazdej instancji mozna bez problemu uzyc tego samego schematu

# ------------------------------------------------------------------------------
# 5.7 Widocznosc
# ------------------------------------------------------------------------------

# Mowi, ktore metody sa dla uzytkownika, a ktore do uzytku wewnetrznego.
# W Pythonie nie ma slow public i private jak w innych jezykach, sa tylko konwencje nazw:

# metoda()    publiczna, "przyciski" klasy, kazdy moze z niej korzystac
# _metoda()   chroniona, funkcja pomocnicza, da sie ja wywolac, ale umownie sie tego nie robi
# __metoda()  prywatna, Python zmienia jej nazwe, wiec proba wywolania z zewnatrz da AttributeError

class Ekspres:

    def zrob_kawe(self):                    # publiczna, "przycisk" dla uzytkownika
        self._podgrzej_wode()
        self._zaparz()
        self.__zapisz_w_liczniku()
        print("Kawa gotowa")

    def _podgrzej_wode(self):               # chroniona, krok pomocniczy
        print('Podgrzewam wode')

    def _zaparz(self):                      # chroniona, krok pomocniczy
        print('Zaparzam kawe')

    def __zapisz_w_liczniku(self):          # prywatna, wewnetrzna sprawa ekspresu
        print("(serwis) +1 kawa w liczniku")

e = Ekspres()
e.zrob_kawe()
# Podgrzewam wode
# Zaparzam kawe
# (serwis) +1 kawa w liczniku
# Kawa gotowa

e._zaparz()                                 # Zaparzam kawe   dziala, ale nie powinno sie tak robic
# e.__zapisz_w_liczniku()                   # AttributeError: 'Ekspres' object has no attribute '__zapisz_w_liczniku'. Did you mean: '_Ekspres__zapisz_w_liczniku'?
e._Ekspres__zapisz_w_liczniku()             # (serwis) +1 kawa w liczniku   zmieniona nazwa, da sie obejsc

# ------------------------------------------------------------------------------
# 5.8 Konstruktor __init__
# ------------------------------------------------------------------------------

# __init__ to konstruktor: metoda wywolywana automatycznie podczas tworzenia instancji (obiektu).
# Sluzy do ustawiania poczatkowego stanu.
# Formalnie to inicjalizator: sam obiekt tworzy wczesniej __new__, a __init__ go tylko wypelnia.

class Osoba:

    def __init__(self):
        print('Tworze nowa osobe')
        self.energia = 100

o1 = Osoba()                                # Tworze nowa osobe
o2 = Osoba()                                # Tworze nowa osobe
print(o1.energia, o2.energia)               # 100 100
o1.energia = 200
print(o1.energia, o2.energia)               # 200 100
print(o1.__dict__, o2.__dict__)             # {'energia': 200} {'energia': 100}

# naprawa pulapki z atrybutem klasy (lista wspolna dla wszystkich, 5.4)
class Pies:
    def __init__(self):
        self.sztuczki = []                  # kazdy pies dostaje swoja wlasna liste

burek = Pies()
azor = Pies()
burek.sztuczki.append('Siad')
print(burek.sztuczki)                       # ['Siad']
print(azor.sztuczki)                        # []

# Pulapka: literowka w nazwie konstruktora
class Kot:
    def _init__(self):                      # _init__ zamiast __init__, to zwykla metoda, Python jej sam nie wywola
        self.imie = 'mruczek'

k = Kot()                                   # nie ma bledu, ale konstruktor sie nie wykonal
# print(k.imie)                             # AttributeError: 'Kot' object has no attribute 'imie'

# self

class Licznik:

    def __init__(self):
        self.wartosc = 0

    def zwieksz(self):
        self.wartosc += 1                   # self.wartosc to wartosc tego konkretnego obiektu

a = Licznik()
b = Licznik()
a.zwieksz()
Licznik.zwieksz(a)                          # to samo co a.zwieksz(), tu widac, ze self = a
b.zwieksz()
print(a.wartosc)                            # 2
print(b.wartosc)                            # 1

# ------------------------------------------------------------------------------
# 5.9 Parametryzacja konstruktora
# ------------------------------------------------------------------------------

class Osoba:

    def __init__(self, imie, wiek, miasto="nieznane"):
        self.imie = imie
        self.wiek = wiek
        self.miasto = miasto

# ala = Osoba()                             # TypeError: Osoba.__init__() missing 2 required positional arguments: 'imie' and 'wiek'
ala = Osoba('Ala', 25, 'Warszawa')
ola = Osoba('Ola', 29)                      # miasto przyjmie wartosc domyslna

print(ala.__dict__)                         # {'imie': 'Ala', 'wiek': 25, 'miasto': 'Warszawa'}
print(ola.__dict__)                         # {'imie': 'Ola', 'wiek': 29, 'miasto': 'nieznane'}

# Pulapka: lista jako wartosc domyslna w konstruktorze
# lista domyslna powstaje raz, przy definicji metody __init__, i jest wspolna dla wszystkich obiektow
class Uczen:
    def __init__(self, imie, oceny=[]):
        self.imie = imie
        self.oceny = oceny

ala = Uczen('Ala')
ola = Uczen('Ola')
ala.oceny.append(5)
print(ola.oceny)                            # [5]

# poprawnie:
class Uczen:
    def __init__(self, imie, oceny=None):
        self.imie = imie
        self.oceny = oceny if oceny is not None else []

ala = Uczen('Ala')
ola = Uczen('Ola')
ala.oceny.append(5)
print(ola.oceny)                            # []

# ##############################################################################
# ###  ZADANIA 5.9                                                           ###
# ##############################################################################

# 5.9.1: Napisz klasę Samochod, której konstruktor przyjmuje marka, spalanie (litry na 100 km)
# i bak z wartością domyślną 50. Poza tym konstruktor ustawia dwa atrybuty, które nie są parametrami:
# paliwo (na start pełny bak) i przebieg = 0.
#
# Dodaj metody:
#   * jedz(km)       liczy potrzebne paliwo (km * spalanie / 100); jeśli wystarczy, zmniejsza paliwo
#                    i zwiększa przebieg, a jeśli nie, wypisuje Fiat: za mało paliwa na 500 km
#   * tankuj(litry)  dolewa paliwo, ale nigdy ponad pojemność baku
#   * opis()         zwraca np. Toyota: przebieg 200 km, w baku 38.0 l.
#
# Utwórz Toyotę (spalanie 6, domyślny bak) i Fiata (spalanie 8, bak 35).
# Toyotą przejedź 200 km, Fiatem spróbuj 500 km, potem 300 km i zatankuj 100 l.
# Wypisz opisy obu aut.

class Samochod:

    def __init__(self, marka, spalanie, bak=50):
        self.marka = marka
        self.spalanie = spalanie
        self.bak = bak
        self.paliwo = bak
        self.przebieg = 0

    def jedz(self, km):
        potrzebne = km * self.spalanie / 100
        if potrzebne <= self.paliwo:
            self.paliwo -= potrzebne
            self.przebieg += km
        else:
            # BLAD: print z przecinkami wstawia spacje miedzy kawalki,
            # wychodzi "Fiat : za mało paliwa na  500  km" zamiast "Fiat: za mało paliwa na 500 km"
            # poprawnie: print(f"{self.marka}: za mało paliwa na {km} km")
            print(self.marka, ": za mało paliwa na ", km, " km")

    def tankuj(self, litry):
        if self.paliwo + litry > self.bak:
            self.paliwo = self.bak
        else:
            self.paliwo += litry

    def opis(self):
        return f"{self.marka}: przebieg {self.przebieg} km, w baku {self.paliwo:.1f} l."

s1 = Samochod("Toyota", 6)
s2 = Samochod("Fiat", 8, 35)

s1.jedz(200)
s2.jedz(500)                                # Fiat : za mało paliwa na  500  km
s2.jedz(300)
s2.tankuj(100)

print(s1.opis())                            # Toyota: przebieg 200 km, w baku 38.0 l.
print(s2.opis())                            # Fiat: przebieg 300 km, w baku 35.0 l.

# ------------------------------------------------------------------------------
# 5.10 Dziedziczenie
# ------------------------------------------------------------------------------

# DRY (Don't Repeat Yourself), czyli nie powtarzaj sie
# Dziedziczenie pozwala stworzyc nowa klase na bazie istniejacej

# Dziedziczenie po jednej klasie

class Zwierze:

    def __init__(self, imie):
        self.imie = imie

    def jedz(self):
        print(f'{self.imie} je')

    def daj_glos(self):
        print(f'{self.imie}: ...')

class Pies(Zwierze):                        # Pies dziedziczy wszystko po Zwierze
    def szczekaj(self):
        print(f'{self.imie}: Hau!')

burek = Pies("Burek")
burek.jedz()                                # Burek je   metoda odziedziczona
burek.szczekaj()                            # Burek: Hau!

# isinstance / issubclass uwzgledniaja dziedziczenie
print(isinstance(burek, Pies))              # True
print(isinstance(burek, Zwierze))           # True
print(issubclass(Pies, Zwierze))            # True

# nadpisywanie metod i polimorfizm
class Kot(Zwierze):
    def daj_glos(self):
        print(f'{self.imie}: Miau!')

class Pies(Zwierze):
    def daj_glos(self):
        print(f'{self.imie}: Hau!')

# polimorfizm: rozne klasy maja metode o tej samej nazwie, a kazda dziala po swojemu
for z in [Pies('Burek'), Kot('Mruczek'), Zwierze('Ryba')]:
    z.daj_glos()
# Burek: Hau!
# Mruczek: Miau!
# Ryba: ...

# super(), wywolanie metody rodzica

class Pracownik:

    def __init__(self, imie, pensja):
        self.imie = imie
        self.pensja = pensja

    def opis(self):
        return f'{self.imie}, pensja: {self.pensja} zl'

class Kierownik(Pracownik):

    def __init__(self, imie, pensja, zespol):
        super().__init__(imie, pensja)      # rodzic ustawia imie i pensje
        self.zespol = zespol                # dziecko doklada wlasny atrybut

    def opis(self):
        tekst = super().opis()                          # bierzemy gotowy opis rodzica
        return f"{tekst}, zespol: {self.zespol} osob"   # i rozszerzamy go

jan = Pracownik("Jan", 6000)
ewa = Kierownik('Ewa', 9000, 5)

print(jan.opis())                           # Jan, pensja: 6000 zl
print(ewa.opis())                           # Ewa, pensja: 9000 zl, zespol: 5 osob
print(ewa.imie)                             # Ewa

# Pulapka: bez super() konstruktor rodzica sie nie wykona, wiec obiekt nie dostanie imienia
class Pracownik:

    def __init__(self, imie, pensja):
        self.imie = imie
        self.pensja = pensja

class Kierownik(Pracownik):
    def __init__(self, imie, pensja, zespol):
        self.zespol = zespol

ewa = Kierownik('Ewa', 900, 5)
# print(ewa.imie)                           # AttributeError: 'Kierownik' object has no attribute 'imie'

# Dziedziczenie po wielu klasach

class Plywak:
    def plyn(self):
        print('Plyne')

class Lotnik:
    def lec(self):
        print('Lece')

class Kaczka(Plywak, Lotnik):
    pass

donald = Kaczka()
donald.plyn()                               # Plyne
donald.lec()                                # Lece

# Kolejnosc dziedziczenia
# MRO (Method Resolution Order): Python szuka metody w klasach od lewej do prawej
# (tak jest przy prostym dziedziczeniu, przy glebszym Python uzywa dokladniejszej reguly C3,
# a dokladna kolejnosc zawsze pokaze __mro__)

class A:
    def kto(self):
        print('A')

class B:
    def kto(self):
        print('B')

class C(A, B):                              # A jest pierwsze, wiec C bierze metode z A
    pass

C().kto()                                   # A
print(C.__mro__)                            # (<class '__main__.C'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>)

# ##############################################################################
# ###  ZADANIA 5.10                                                          ###
# ##############################################################################

# 5.10.1: Napisz klasę Pojazd(marka) z metodą opis() zwracającą Pojazd: Toyota.
# Napisz klasę Rower(Pojazd), która nadpisuje opis() tak, by zwracała Rower marki Kross.

class Pojazd:
    def __init__(self, marka):
        self.marka = marka

    def opis(self):
        return f'Pojazd: {self.marka}'

class Rower(Pojazd):                        # Rower dziedziczy konstruktor po Pojazd
    def opis(self):
        return f'Rower marki {self.marka}'

print(Pojazd('Toyota').opis())              # Pojazd: Toyota
print(Rower('Kross').opis())                # Rower marki Kross

# 5.10.3: Napisz klasę bazową Figura z metodą pole() zwracającą 0 oraz klasy Kwadrat(a)
# i Kolo(r) (przyjmij π = 3.14), które ją nadpisują. W jednej pętli wypisz pole każdej figury z listy
# [Kwadrat(2), Kolo(1), Kwadrat(3)] i policz sumę pól.

class Figura:
    def pole(self):
        return 0

class Kwadrat(Figura):
    def __init__(self, a):
        self.a = a

    def pole(self):
        return self.a ** 2

class Kolo(Figura):
    def __init__(self, r):
        self.r = r

    def pole(self):
        return 3.14 * self.r ** 2

suma = 0
for f in [Kwadrat(2), Kolo(1), Kwadrat(3)]:
    print(f'{type(f).__name__}: {f.pole()}')
    suma += f.pole()
print(f'Suma pol: {suma}')
# Kwadrat: 4
# Kolo: 3.14
# Kwadrat: 9
# Suma pol: 16.14

# 5.10.4: Klasy Telefon i Aparat mają metodę o tej samej nazwie opis().
# Bez uruchamiania: co wypiszą dwie ostatnie linie? Potem sprawdź przez __mro__
# kolejność przeszukiwania klas dla obu smartfonów i zobacz, czy SmartfonB umie zadzwonić.

class Telefon:
    def opis(self):
        return "Jestem telefonem"
    def zadzwon(self):
        return "Dzwonię..."

class Aparat:
    def opis(self):
        return "Jestem aparatem"
    def zrob_zdjecie(self):
        return "Pstryk!"

class SmartfonA(Telefon, Aparat):
    pass

class SmartfonB(Aparat, Telefon):
    pass

print(SmartfonA().opis())                   # Jestem telefonem   Telefon jest pierwszy z lewej
print(SmartfonB().opis())                   # Jestem aparatem    Aparat jest pierwszy z lewej

print(SmartfonA.__mro__)                    # (<class '__main__.SmartfonA'>, <class '__main__.Telefon'>, <class '__main__.Aparat'>, <class 'object'>)
print(SmartfonB.__mro__)                    # (<class '__main__.SmartfonB'>, <class '__main__.Aparat'>, <class '__main__.Telefon'>, <class 'object'>)
print(SmartfonB().zadzwon())                # Dzwonię...   umie, bo dziedziczy tez po Telefon

# ------------------------------------------------------------------------------
# 5.11 Metody i klasy abstrakcyjne
# ------------------------------------------------------------------------------

# klasa abstrakcyjna to szablon dla innych klas: nie tworzy sie z niej obiektow,
# a kazda klasa dziedziczaca MUSI zaimplementowac jej metody abstrakcyjne

from abc import ABC, abstractmethod

class Figura(ABC):                          # klasa abstrakcyjna
    @abstractmethod
    def pole(self):                         # kazda figura musi miec metode pole()
        pass

    def opis(self):                         # zwykla metoda, wspolna dla wszystkich
        return f'{type(self).__name__} o polu {self.pole()}'   # type(self).__name__ daje nazwe klasy, np. Kolo

class Kolo(Figura):
    def __init__(self, r):
        self.r = r

    def pole(self):                         # implementacja wymagana
        return 3.14 * self.r ** 2

k = Kolo(5)
print(k.pole())                             # 78.5
print(k.opis())                             # Kolo o polu 78.5
# Figura()                                  # TypeError: Can't instantiate abstract class Figura without an implementation for abstract method 'pole'

# Pulapka: literowka w nazwie metody (Pole zamiast pole), wiec pole() dalej nie jest zaimplementowane
# class Kwadrat(Figura):
#     def __init__(self, a):
#         self.a = a
#     def Pole(self):
#         return self.a ** 2
#
# Kwadrat(2)                                # TypeError: Can't instantiate abstract class Kwadrat without an implementation for abstract method 'pole'

# Pulapka: bez dziedziczenia po ABC @abstractmethod nic nie wymusza, dziala jak zwykla klasa
class Figura:
    @abstractmethod
    def pole(self):
        pass

Figura()                                    # nie ma bledu, obiekt sie tworzy

# ##############################################################################
# ###  ZADANIA 5.11                                                          ###
# ##############################################################################

# 5.11.1: Napisz klasę abstrakcyjną Platnosc z metodą abstrakcyjną zaplac(kwota) oraz klasy Karta i Blik,
# które ją implementują. W jednej pętli zapłać 50 zł każdą metodą.

class Platnosc(ABC):
    @abstractmethod
    def zaplac(self, kwota):
        pass

class Karta(Platnosc):
    def zaplac(self, kwota):
        print(f'Place karta {kwota} zl')

class Blik(Platnosc):
    def zaplac(self, kwota):
        print(f'Place blikiem {kwota} zl')

for platnosc in [Karta(), Blik()]:
    platnosc.zaplac(50)
# Place karta 50 zl
# Place blikiem 50 zl

# ------------------------------------------------------------------------------
# 5.12 Metody magiczne
# ------------------------------------------------------------------------------

# Metody magiczne (__nazwa__, "dunder") pozwalaja obiektom wspolpracowac z mechanizmami Pythona: print(), len(), [], ==, in ...

# __str__ i __repr__

class Osoba:
    def __init__(self, imie, wiek):
        self.imie = imie
        self.wiek = wiek

o = Osoba('Ala', 30)
print(o)                                    # <__main__.Osoba object at 0x7ba3a4721ca0>
print([o, Osoba('Ola', 24)])                # [<__main__.Osoba object at 0x7df062665ca0>, <__main__.Osoba object at 0x7df06264a450>]

class Osoba:
    def __init__(self, imie, wiek):
        self.imie = imie
        self.wiek = wiek

    def __str__(self):                      # dla ludzi, uzywa go print() i str()
        return f'Osoba: {self.imie}, {self.wiek}'

    def __repr__(self):                     # dla programisty, uzywany np. przy wypisywaniu listy
        return f"Osoba({self.imie!r}, {self.wiek})"

o = Osoba('Ala', 30)
print(o)                                    # Osoba: Ala, 30
print([o, Osoba('Ola', 24)])                # [Osoba('Ala', 30), Osoba('Ola', 24)]

# Pulapka: __str__ musi zwrocic napis (str)
# class Osoba:
#     def __init__(self, imie, wiek):
#         self.imie = imie
#         self.wiek = wiek
#     def __str__(self):
#         return self.wiek
#
# print(Osoba('Ala', 30))                   # TypeError: __str__ returned non-string (type int)

# __getitem__ i __len__
# __getitem__ pozwala wyciagac elementy przez [] (indeks, wycinek)

class Zespol:
    def __init__(self, czlonkowie):
        self.czlonkowie = czlonkowie

    def __getitem__(self, index):
        return self.czlonkowie[index]

    def __len__(self):
        return len(self.czlonkowie)

z = Zespol(['Rafal', 'Kamil', 'Patrycja', 'Roman'])
print(z[0])                                 # Rafal
print(z[-1])                                # Roman
print(len(z))                               # 4
print(z[0:2])                               # ['Rafal', 'Kamil']
print('Rafal' in z)                         # True   bez __contains__ Python sprawdza po kolei przez __getitem__

# __setitem__
# __setitem__ pozwala przypisywac przez [] i np. sprawdzac poprawnosc danych

class Dziennik:
    def __init__(self):
        self.oceny = {}

    def __setitem__(self, przedmiot, ocena):
        if not 1 <= ocena <= 6:
            raise ValueError("Ocena musi byc pomiedzy 1 a 6")
        self.oceny[przedmiot] = ocena

    def __getitem__(self, przedmiot):
        return self.oceny[przedmiot]

d = Dziennik()
d['matma'] = 5
print(d['matma'])                           # 5
# d['fizyka'] = 9                           # ValueError: Ocena musi byc pomiedzy 1 a 6

# __eq__, czyli kiedy dwa obiekty sa "takie same" przy ==
class Punkt:
    def __init__(self, x, y):
        self.x = x
        self.y = y

print(Punkt(1,2) == Punkt(1,2))             # False   bez __eq__ == sprawdza, czy to ten sam obiekt

class Punkt:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, inny):
        return self.x == inny.x and self.y == inny.y

print(Punkt(1,2) == Punkt(1,2))             # True
print(Punkt(1,2) == Punkt(2,1))             # False

# Pulapka: porownanie z czyms, co nie jest punktem
# print(Punkt(1,2) == 5)                    # AttributeError: 'int' object has no attribute 'x'

# poprawnie: sprawdzamy typ, a dla obcego typu zwracamy NotImplemented
class Punkt:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, inny):
        if not isinstance(inny, Punkt):
            return NotImplemented           # Python sprobuje wtedy innego sposobu i da po prostu False
        return self.x == inny.x and self.y == inny.y

print(Punkt(1,2) == Punkt(1,2))             # True
print(Punkt(1,2) == 5)                      # False

# inne przydatne: __contains__ (dla in), __iter__ (dla petli for), __add__ (dla +), __lt__ (dla <), __gt__ (dla >)

# ##############################################################################
# ###  ZADANIA 5.12                                                          ###
# ##############################################################################

# 5.12.1: Napisz klasę Produkt(nazwa, cena) z __str__ zwracającym Kawa, 18.99 zł i __repr__ zwracającym
# Produkt('Kawa', 18.99). Wypisz jeden produkt i listę dwóch produktów.

class Produkt:
    def __init__(self, nazwa, cena):
        self.nazwa = nazwa
        self.cena = cena

    def __str__(self):
        return f"{self.nazwa}, {self.cena} zł"

    # Uwaga: apostrofy wpisane recznie psuja sie dla nazwy z apostrofem, wyjdzie Produkt('Lay's', 5.99)
    # lepiej: return f"Produkt({self.nazwa!r}, {self.cena})", tak jak w Osoba wyzej
    def __repr__(self):
        return f"Produkt('{self.nazwa}', {self.cena})"

produkt_1 = Produkt("Kawa", 18.99)
produkt_2 = Produkt("Herbata", 12.50)

print(produkt_1)                            # Kawa, 18.99 zł
print([produkt_1, produkt_2])               # [Produkt('Kawa', 18.99), Produkt('Herbata', 12.5)]

# 5.12.2: Napisz klasę Playlista(utwory) z __getitem__ i __len__. Dla ["Intro", "Hit", "Ballada", "Outro"]
# wypisz pierwszy i ostatni utwór, dwa pierwsze (wycinkiem), liczbę utworów i wszystkie utwory w pętli.

class Playlista:
    def __init__(self, utwory):
        self.utwory = utwory

    def __getitem__(self, index):
        return self.utwory[index]

    def __len__(self):
        return len(self.utwory)

playlista_1 = Playlista(["Intro", "Hit", "Ballada", "Outro"])

print(playlista_1[0])                       # Intro
print(playlista_1[-1])                      # Outro
print(playlista_1[:2])                      # ['Intro', 'Hit']
print(len(playlista_1))                     # 4

for utwor in playlista_1:                   # petla dziala dzieki __getitem__
    print(utwor)
# Intro
# Hit
# Ballada
# Outro

# ------------------------------------------------------------------------------
# 5.13 Hermetyzacja
# ------------------------------------------------------------------------------

# Ukrywanie atrybutow

class Konto:
    def __init__(self, saldo):
        self.__saldo = saldo                # podwojny podkreslnik, Python zmienia nazwe atrybutu (nie jest naprawde ukryty)

konto = Konto(1000)
# print(konto.__saldo)                      # AttributeError: 'Konto' object has no attribute '__saldo'
print(konto.__dict__)                       # {'_Konto__saldo': 1000}   Python zmienil nazwe

# Proba nadpisania z zewnatrz
konto.__saldo = 99999                       # poza klasa nazwa sie nie zmienia, wiec powstaje NOWY atrybut __saldo
print(konto._Konto__saldo)                  # 1000   prawdziwe saldo bez zmian
konto._Konto__saldo = 9999                  # przez zmieniona nazwe da sie to obejsc
print(konto._Konto__saldo)                  # 9999

# Kontrolowany dostep: @property (getter) i @nazwa.setter (setter)

class Konto:
    def __init__(self, saldo):
        self.saldo = saldo                  # to juz idzie przez setter, wiec walidacja dziala tez przy tworzeniu

    @property                               # getter, odczyt jak zwyklego atrybutu: konto.saldo
    def saldo(self):
        return self.__saldo

    @saldo.setter                           # setter, wolany przy konto.saldo = ...
    def saldo(self, wartosc):
        if wartosc < 0:
            raise ValueError('Saldo nie moze byc ujemne!')
        self.__saldo = wartosc

konto = Konto(1000)
print(konto.saldo)                          # 1000
konto.saldo = 500
print(konto.saldo)                          # 500
# konto.saldo = -100                        # ValueError: Saldo nie moze byc ujemne!
# Konto(-100)                               # ValueError: Saldo nie moze byc ujemne!

# property bez settera = atrybut tylko do odczytu, np. wartosc liczona z innych atrybutow

class Prostokat:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    @property
    def pole(self):
        return self.a * self.b

p = Prostokat(3, 4)
print(p.pole)                               # 12   bez nawiasow, jak atrybut
# p.pole = 100                              # AttributeError: property 'pole' of 'Prostokat' object has no setter

# Pulapka: nieskonczona rekurencja w getterze
class Konto:
    @property
    def saldo(self):
        return self.saldo                   # wola sam siebie, powinno byc self.__saldo

# Konto().saldo                             # RecursionError: maximum recursion depth exceeded

# ##############################################################################
# ###  ZADANIA 5.13                                                          ###
# ##############################################################################

# 5.13.1: Napisz klasę Produkt(nazwa, cena), w której cena jest property z setterem: cena nie może być ujemna
# (ValueError("Cena nie może być ujemna!")). Walidacja ma działać także przy tworzeniu obiektu. Dodaj metodę obnizka(kwota),
# która obniża cenę o podaną kwotę, również przez setter. Sprawdź: kawa za 20 zł, obniżka o 5, potem obniżka o 100,
# a na koniec Produkt("sok", -3).

class Produkt:
    def __init__(self, nazwa, cena):
        self.nazwa = nazwa
        self.cena = cena                    # przez setter, wiec walidacja dziala przy tworzeniu

    @property
    def cena(self):
        return self.__cena

    @cena.setter
    def cena(self, wartosc):
        if wartosc < 0:
            raise ValueError("Cena nie może być ujemna!")
        self.__cena = wartosc

    def obnizka(self, kwota):
        self.cena = self.cena - kwota       # tez przez setter

kawa = Produkt("kawa", 20)
print(f"{kawa.nazwa}: {kawa.cena} zl")      # kawa: 20 zl
kawa.obnizka(5)
print(f"Po obnizce o 5 zl: {kawa.cena} zl") # Po obnizce o 5 zl: 15 zl
# kawa.obnizka(100)                         # ValueError: Cena nie może być ujemna!
# Produkt("sok", -3)                        # ValueError: Cena nie może być ujemna!

# ------------------------------------------------------------------------------
# 5.14 Dokumentowanie klas
# ------------------------------------------------------------------------------

# docstring to napis zaraz pod linia class / def, Python zapisuje go w __doc__

class Kalkulator:
    "Prosty kalkulator wykonujacy podstawowe operacje matematyczne."

    def dodaj(self, a, b):
        "Zwraca sume dwoch liczb a i b"
        return a + b

print(Kalkulator.__doc__)                   # Prosty kalkulator wykonujacy podstawowe operacje matematyczne.
# help(Kalkulator)                          # pelna pomoc o klasie, wyjscie z ekranu pomocy klawiszem q

# dluzszy docstring w potrojnym cudzyslowie, typowy uklad: opis, argumenty, wynik, bledy

class Kalkulator:
    """
    Prosty kalkulator wykonujacy podstawowe operacje matematyczne.

    Metody:
        dodaj(a, b): zwraca sume dwoch liczb
    """

    def dodaj(self, a, b):
        """
        Funkcja sumowania.

        Args:
            a: pierwsza liczba do sumy
            b: druga liczba do sumy

        Returns:
            Suma liczb a i b.

        Raises:
            TypeError: gdy a i b nie da sie do siebie dodac
        """
        return a + b

print(Kalkulator.__doc__)                   # wypisze docstring klasy
print(Kalkulator.dodaj.__doc__)             # wypisze docstring metody dodaj

# ##############################################################################
# ###  ZADANIA 5.14                                                          ###
# ##############################################################################

# 5.14.1: Napisz dowolną własną klasę (np. Lampa, Kot, Konto, co chcesz) z co najmniej jedną metodą, która przyjmuje argument.
# Dopisz własnymi słowami docstring do klasy (czym jest) i do metody (co robi i co oznacza jej argument).
# Na koniec wypisz obie dokumentacje przez print i __doc__.

class Lampa:
    """Lampa, ktorej mozna ustawiac jasnosc."""

    def __init__(self):
        self.jasnosc = 0

    def ustaw_jasnosc(self, poziom):
        """Ustawia jasnosc lampy. poziom: liczba od 0 (zgaszona) do 100 (pelna moc)."""
        self.jasnosc = poziom

print(Lampa.__doc__)                        # Lampa, ktorej mozna ustawiac jasnosc.
print(Lampa.ustaw_jasnosc.__doc__)          # Ustawia jasnosc lampy. poziom: liczba od 0 (zgaszona) do 100 (pelna moc).

# ------------------------------------------------------------------------------
# 5.15 Iteratory
# ------------------------------------------------------------------------------

# Iterator to obiekt, ktory podaje kolejne elementy przez next() i pamieta, gdzie skonczyl.
# Petla for pod spodem zawsze z niego korzysta. Iterator ma dwie metody magiczne:
# __iter__   zwraca sam siebie (self)
# __next__   zwraca kolejna wartosc, a gdy nic juz nie ma, zglasza StopIteration
# lista nie jest iteratorem: ma tylko __iter__, ktore za kazdym razem daje nowy obiekt list_iterator

nums = [1, 2, 3]
nums_iterator = nums.__iter__()
print(nums_iterator.__next__())             # 1
print(nums_iterator.__next__())             # 2
print(nums_iterator.__next__())             # 3
# print(nums_iterator.__next__())           # StopIteration

# to samo krocej, przez funkcje wbudowane iter() i next()
it = iter(nums)
print(next(it))                             # 1
print(next(it))                             # 2
print(next(it))                             # 3
# print(next(it))                           # StopIteration

# iterable vs iterator
# * iterable (obiekt iterowalny): ma __iter__ (np. list, str, dict)
# * iterator: ma __iter__ oraz __next__ i pamieta swoja pozycje

# Co naprawde robi petla for pod spodem

animals = ['pies', 'papuga', 'malpa']

# zwykla petla for
for animal in animals:
    print(animal)
# pies
# papuga
# malpa

# to samo recznie
animals_iterator = iter(animals)            # 1. zrob iterator z listy
while True:
    try:
        animal = next(animals_iterator)     # 2. wez kolejny element
        print(animal)
    except StopIteration:                   # 3. koniec elementow, wyjdz z petli
        break
# pies
# papuga
# malpa

# wlasny iterator: klasa z __iter__ i __next__

class Odliczanie:
    def __init__(self, start):
        self.aktualna = start

    def __iter__(self):
        return self                         # obiekt sam jest swoim iteratorem

    def __next__(self):
        if self.aktualna <= 0:
            raise StopIteration             # koniec, petla for sama to zlapie
        wartosc = self.aktualna
        self.aktualna -= 1
        return wartosc

for liczba in Odliczanie(3):
    print(liczba)
# 3
# 2
# 1

odl = Odliczanie(2)
print(next(odl))                            # 2
print(next(odl))                            # 1
# print(next(odl))                          # StopIteration

# Pulapka: iteratory sie zuzywaja (tak jak generatory)
o = iter([3, 2, 1])
print(list(o))                              # [3, 2, 1]
print(list(o))                              # []

# next() z wartoscia domyslna nie rzuca StopIteration
it = iter([1])
print(next(it))                             # 1
print(next(it, 'Koniec'))                   # Koniec

# przyklad na wlasnej klasie: __iter__ zwraca iterator, wiec po obiekcie mozna chodzic petla for

class Uzytkownicy:
    def __init__(self):
        self.uzytkownicy = {}

    def dodaj(self, login, haslo):
        self.uzytkownicy[login] = haslo

    def usun(self, login):
        self.uzytkownicy.pop(login)

    def __iter__(self):
        return iter(self.uzytkownicy.items())

uzytkownicy = Uzytkownicy()
uzytkownicy.dodaj('tak', 'haslo')
uzytkownicy.dodaj('nie', 'haslo123')

for login, haslo in uzytkownicy:
    print(f'Nazwa uzytkownika {login}')
    print(f'Hasło: {haslo}')
# Nazwa uzytkownika tak
# Hasło: haslo
# Nazwa uzytkownika nie
# Hasło: haslo123
