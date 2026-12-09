# Trzeci dzien

# ==============================================================================
# 9. WPROWADZENIE DO ASYNCHRONICZNOSCI W PYTHONIE
# ==============================================================================

# ------------------------------------------------------------------------------
# 9.1 Biblioteka threading
# ------------------------------------------------------------------------------

import threading
import time

def zadanie(nazwa, ile):
    for i in range(ile):
        print(f'[{nazwa}] krok {i}')
        time.sleep(0.5)

# tworzymy dwa watki
w1 = threading.Thread(target=zadanie, args=("A", 3))
w2 = threading.Thread(target=zadanie, args=("B", 3))

w1.start()                                      # start() uruchamia watek
w2.start()
w1.join()                                       # czeka, az watek sie skonczy
w2.join()

print('Wszystkie watki sa zakonczone')

# [A] krok 0
# [B] krok 0
# ... (kolejnosc A i B moze sie przeplatac)
# Wszystkie watki sa zakonczone

# Jak jest krotka z jednym elementem
# (3) to zwykla liczba w nawiasie, a nie krotka
# zeby utworzyc krotke z jednym elementem, musimy dac przecinek (3,)

# skrocenie czasu dzialania operacji na funkcjach

import threading, time

def pobierz(nr):
    print(f'Start pobierania {nr}')
    time.sleep(2)                               # symulacja czekania na siec
    print(f'Koniec pobierania {nr}')

start = time.perf_counter()
watki = [threading.Thread(target=pobierz, args=(i,)) for i in range(3)]

for w in watki:
    w.start()
for w in watki:
    w.join()
print(f'Czas {time.perf_counter()-start:.1f} s')  # Czas 2.0 s, a nie 6 s, bo watki czekaja jednoczesnie

# Pulapka
# args przekazujemy jako krotke, wiec jak jeden element to (1,)

# przekazujemy funkcje, a nie wywolanie funkcji
# ZLE: target=pobierz() wywoluje funkcje od razu, a do Thread trafia jej wynik (tu dodatkowo TypeError, bo brakuje nr)
# watki =[threading.Thread(target=pobierz(), args=(i,)) for i in range(3)]

# Pulapka brak join()

import threading
import time

def praca():
    time.sleep(0.8)
    print('watek sie skonczyl')

w = threading.Thread(target=praca)
w.start()

print('Koniec Programu?')                       # wypisze sie pierwsze

# Koniec Programu?
# watek sie skonczyl  (pojawi sie dopiero po 0.8 s, w trakcie kolejnych przykladow,
#                      bo glowny program nie czeka na watek i idzie dalej)

# Race condition, czyli wyscig: kilka watkow zmienia te sama zmienna jednoczesnie
# i nadpisuja sobie wyniki

import threading
import time

licznik = 0

def dodaj():
    global licznik                              # pracujemy na zmiennej licznik z zewnatrz
    for _ in range(100):
        tmp = licznik
        time.sleep(0.0001)                      # zasypianie watku
        licznik = tmp + 1

watki = [threading.Thread(target=dodaj) for i in range(5)]
for w in watki: w.start()
for w in watki: w.join()

print(licznik)                                  # np. 100 albo 101, a powinno byc 500 (wynik moze sie roznic miedzy uruchomieniami)

# Lock()
import threading
import time

licznik = 0
lock = threading.Lock()

def dodaj_bezpiecznie():
    global licznik                              # pracujemy na zmiennej licznik z zewnatrz
    for _ in range(100):
        with lock:                              # tylko jeden watek naraz
            tmp = licznik
            time.sleep(0.0001)                  # zasypianie watku
            licznik = tmp + 1

watki = [threading.Thread(target=dodaj_bezpiecznie) for i in range(5)]
for w in watki: w.start()
for w in watki: w.join()

print(licznik)                                  # 500 wykonal sie poprawnie

# ThreadPoolExecutor
# Thread nie zwraca wyniku z funkcji. Gdy potrzebujemy wynikow, mozna uzyc ThreadPoolExecutor

import time
from concurrent.futures import ThreadPoolExecutor

def pobierz(nr):
    time.sleep(1)
    return f'dane {nr}'

with ThreadPoolExecutor() as pula:
    wyniki = list(pula.map(pobierz, [1,2,3]))

print(wyniki)                                   # ['dane 1', 'dane 2', 'dane 3']

# ##############################################################################
# ###  ZADANIA 9.1                                                           ###
# ##############################################################################

# 9.1.1: Napisz funkcję sprawdz(adres), która "sprawdza" stronę przez
# time.sleep(1) i zapisuje do słownika wyniki[adres] = "OK". Uruchom
# ją w osobnych wątkach dla ["a.pl", "b.pl", "c.pl"], poczekaj na wszystkie
# i wypisz słownik oraz czas (ok. 1s).

import threading
import time

wyniki = {}

def sprawdz(adres):
    time.sleep(1)
    wyniki[adres] = "OK"

adresy = ["a.pl", "b.pl", "c.pl"]
watki = []

start = time.perf_counter()

for adres in adresy:
    watek = threading.Thread(target=sprawdz, args=(adres,))
    watki.append(watek)
    watek.start()

for watek in watki:
    watek.join()

koniec = time.perf_counter()

print(wyniki)                                   # {'a.pl': 'OK', 'b.pl': 'OK', 'c.pl': 'OK'} (kolejnosc moze byc inna)
print(f"Czas wykonania: {koniec - start:.2f} s")  # Czas wykonania: 1.00 s

# 9.1.3: Cztery kasy (wątki) sprzedają po 50 biletów, każda zwiększa wspólny
# licznik sprzedane (z time.sleep(0.0001) między odczytem a zapisem, jak w
# przykładzie). Bez zabezpieczenia wynik jest za mały,
# popraw to Lock-iem tak, żeby wyszło 200.

import threading
import time

sprzedane = 0
blokada = threading.Lock()

def kasa():
    global sprzedane

    for _ in range(50):
        with blokada:
            aktualne = sprzedane
            time.sleep(0.0001)
            sprzedane = aktualne + 1

watki = []

for _ in range(4):
    watek = threading.Thread(target=kasa)
    watki.append(watek)
    watek.start()

for watek in watki:
    watek.join()

print(f"Sprzedano biletow: {sprzedane}")        # Sprzedano biletow: 200

# ------------------------------------------------------------------------------
# 9.2 Zatrzymywanie watku i watki jako demony
# ------------------------------------------------------------------------------

print("*"*60)

# Zatrzymywanie watku
# W Pythonie nie da sie zabic watku z zewnatrz. Nie istnieje kill() ani stop()

# threading.Event

import threading
import time

stop = threading.Event()

def pracownik():
    licznik = 0
    while not stop.is_set():                    # sprawdza flage w kazdym obrocie petli
        licznik += 1
        print(f'Pracuje... {licznik}')
        time.sleep(0.5)
    print("watek: dostalem sygnal, koncze porzadnie")

w = threading.Thread(target=pracownik)
w.start()

time.sleep(1.6)
stop.set()
w.join()
print('main: watek zakonczony')

# Pracuje... 1
# Pracuje... 2
# Pracuje... 3
# Pracuje... 4
# watek: dostalem sygnal, koncze porzadnie
# main: watek zakonczony

# w.join(timeout=2) nie zatrzymuje watku, tylko czeka na niego maksymalnie 2 s; czy sie skonczyl, sprawdzamy w.is_alive()

# Watki jako demony
# Watek-demon (daemon) dziala w tle i jest automatycznie zabijany, gdy glowny program sie konczy
print("*"*60)
print("*"*60)
print("*"*60)

import threading
import time

def w_tle():
    while True:
        print('...pracuje w tle...')
        time.sleep(2)

d = threading.Thread(target=w_tle, daemon=True) # daemon domyslnie jest False
d.start()
# Gdy daemon jest False, watek z nieskonczona petla nie pozwoli zakonczyc programu, bedzie dzialal w nieskonczonosc

time.sleep(7)
print('Glowny program sie konczy, demon zostaje zabity')
# Uwaga: w tym pliku program po tym napisie dalej dziala (kolejne przyklady),
# wiec demon jeszcze chwile wypisuje "...pracuje w tle...". Zginie dopiero na samym koncu pliku.

# ##############################################################################
# ###  ZADANIA 9.2                                                           ###
# ##############################################################################

# 9.2.2: Napisz program, w którym wątek-demon co 0.5 s wypisuje Autozapis...,
# a główny program wykonuje 3 "kroki pracy" (po 1 s każdy, wypisując Krok 1,
# Krok 2, Krok 3) i kończy się komunikatem Koniec pracy.

import threading
import time

def autozapis():
    while True:
        time.sleep(0.5)
        print("Autozapis...")

d = threading.Thread(target=autozapis, daemon=True)
d.start()

for i in range(1, 4):
    time.sleep(1)
    print("Krok", i)

print("Koniec pracy")

# Autozapis...
# Krok 1
# Autozapis...
# Autozapis...
# Krok 2
# ...
# Krok 3
# Koniec pracy
# (kolejnosc Autozapis i Krok moze sie roznic, bo w pelnych sekundach oba watki pisza jednoczesnie)

# 9.1: Uruchom dwa wątki, które wypisują liczby 1-5 z opóźnieniem 0.3s. Zaobserwuj
# przeplatanie.

import threading
import time

def licz(nazwa):
    for i in range(1, 6):
        print(f"{nazwa}: {i}")
        time.sleep(0.3)

w1 = threading.Thread(target=licz, args=("A",))
w2 = threading.Thread(target=licz, args=("B",))
w1.start()
w2.start()
w1.join()
w2.join()

# A: 1
# B: 1
# A: 2
# B: 2
# ...
# A: 5
# B: 5
# (kolejnosc A i B moze sie roznic, bo oba watki pisza w tych samych chwilach)

# 9.2*: Stwórz wątek-demon, który co sekundę wypisuje "tik". Główny
# program niech działa 3 sekundy i się kończy.

import threading
import time

def zegar():
    while True:
        print("tik")
        time.sleep(1)

d = threading.Thread(target=zegar, daemon=True)
d.start()
time.sleep(3)
print("Koniec")

# tik
# tik
# tik
# Koniec
# (demon ginie razem z programem, wiec po Koniec nic juz sie nie wypisze)
