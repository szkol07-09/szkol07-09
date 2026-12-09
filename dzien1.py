# Pierwszy dzien

# ==============================================================================
# 1. LISTY
# ==============================================================================

# ------------------------------------------------------------------------------
# 1.1 Tworzenie list
# ------------------------------------------------------------------------------

pusta = []                                          # pusta lista
print(pusta)                                        # []
liczby = [2,5,4,6,8,5,4]                            # liczby
print(liczby)                                       # [2, 5, 4, 6, 8, 5, 4]
zmiennoprzeci = [5.8,3.2,7.5,9.6,2.6]               # lista float
print(zmiennoprzeci)                                # [5.8, 3.2, 7.5, 9.6, 2.6]
napisy = ['str','jablko','ania','banan']            # lista napisow str
print(napisy)                                       # ['str', 'jablko', 'ania', 'banan']
prawda = [True, False, True, False]                 # lista bool
print(prawda)                                       # [True, False, True, False]
# Odradzam tworzenia mieszanych list --> Bledy typu danych
mieszana = [True, 'banan',5,'ania',False,6.7]
print(mieszana)                                     # [True, 'banan', 5, 'ania', False, 6.7]

# funkcja list()
pusta_z_list = list()                               # lista z funkcji list()
print(pusta_z_list)                                 # []
str_z_list = list('PYthon')                         # list z funkcji list() -str
print(str_z_list)                                   # ['P', 'Y', 't', 'h', 'o', 'n']
range_z_list = list(range(5))                       # list z funkcji list() z range()
print(range_z_list)                                 # [0, 1, 2, 3, 4]

# mnozenie
mnozenie = [None] * 5
print(mnozenie)                                     # [None, None, None, None, None]
mnozenie2 = ['?'] * 5
print(mnozenie2)                                    # ['?', '?', '?', '?', '?']
mnozenie3 = [0] * 5
print(mnozenie3)                                    # [0, 0, 0, 0, 0]
mnozenie4 = [0,2] * 5
print(mnozenie4)                                    # [0, 2, 0, 2, 0, 2, 0, 2, 0, 2]

# list comprehension - tworzenie
liczby = [ 2,0,6,-2,7,3,0,-3,8,2]               # przykladowa lista
dodatnie = [x for x in liczby if x > 0]         # filtr: zostaja tylko liczby > 0, zamiast petli for
print(dodatnie)                                 # [2, 6, 7, 3, 8, 2]
znaki = ['+' if x > 0 else '-' for x in liczby]
print(znaki)                                    # ['+', '-', '+', '-', '+', '+', '-', '-', '+', '+']
ujemne_jako_zero = [x if x > 0 else 0 for x in liczby]
print(ujemne_jako_zero)                         # [2, 0, 6, 0, 7, 3, 0, 0, 8, 2]
dodatnie_parzyste = [x if x % 2 == 0 else 0 for x in liczby if x > 0]
print(dodatnie_parzyste)                        # [2, 6, 0, 0, 8, 2]

# Listy ze slownikow
slownik = {'imie':'Ania','wiek':30,'miasto':'Krakow'}
lista_z_slownika = list(slownik)
lista_z_slownika = list(slownik.keys())
print(lista_z_slownika)                             # ['imie', 'wiek', 'miasto']

lista_z_slownika2 = list(slownik.values())
print(lista_z_slownika2)                            # ['Ania', 30, 'Krakow']

# Pulapka
mnozenie = [[0]] * 5
print(mnozenie)                                     # [[0], [0], [0], [0], [0]]
mnozenie[0][0] = 8
print(mnozenie)                                     # [[8], [8], [8], [8], [8]]  wszystkie elementy to ta sama lista

mnozenie = [[0]*3] * 5
print(mnozenie)                                     # [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]]
mnozenie[0][0] = 8
print(mnozenie)                                     # [[8, 0, 0], [8, 0, 0], [8, 0, 0], [8, 0, 0], [8, 0, 0]]

# ##############################################################################
# ###  ZADANIA 1.1                                                           ###
# ##############################################################################

# 1.1.1: Bez pisania pętli stwórz: listę 10 zer, listę 4 elementów "?" oraz
# listę liter słowa "programowanie".

# 1 Sposob
# *******************************************************

list1 = [0] * 10
list2 = ["?"] * 4
list3 = list("programownaie")

print (f"{list1}\n{list2}\n{list3}")
# [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
# ['?', '?', '?', '?']
# ['p', 'r', 'o', 'g', 'r', 'a', 'm', 'o', 'w', 'n', 'a', 'i', 'e']

# 2 Sposob
# *******************************************************

l1=[0]*10
print(l1)                                   # [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
l2=['?']*4
print(l2)                                   # ['?', '?', '?', '?']
l3=list('programowanie')
print(l3)                                   # ['p', 'r', 'o', 'g', 'r', 'a', 'm', 'o', 'w', 'a', 'n', 'i', 'e']

# 3 Sposob
# *******************************************************

lists = []
lists.append([0]*10)
lists.append(['?']*4)
lists.append(list('programowanie'))
for elem in lists:
    print(elem)
# [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
# ['?', '?', '?', '?']
# ['p', 'r', 'o', 'g', 'r', 'a', 'm', 'o', 'w', 'a', 'n', 'i', 'e']

# 1.1.2: Mając temperatury = [12, -3, 0, 25, -8, 17], utwórz nową listę,
# w której temperatury ujemne zamienisz na 0, a pozostałe zostawisz bez zmian.

# 1 Sposob
# *******************************************************

temp = [12, -3, 0, 25, -8, 17]

list_comp = [x if x > 0 else 0 for x in temp]
print (list_comp)                           # [12, 0, 0, 25, 0, 17]

# 2 Sposob
# *******************************************************

temperatury = [12, -3, 0, 25, -8, 17]
temperatury2 = [x if x>0 else 0 for x in temperatury]
print(temperatury2)                         # [12, 0, 0, 25, 0, 17]

# 3 Sposob
# *******************************************************

test = [12, -3, 0, 25, -8, 17]
print([x if x>0 else 0 for x in test])      # [12, 0, 0, 25, 0, 17]

# 1.1.3: Z tej samej listy utwórz: listę samych temperatur dodatnich oraz listę opisów
# "ciepło" (powyżej 15) / "zimno" (pozostałe) dla każdej temperatury.

# 1 Sposob
# *******************************************************

temp = [12, -3, 0, 25, -8, 17]

list_comp1 = ['cieplo' if x > 15 else 'zimno' for x in temp]
print (list_comp1)                          # ['zimno', 'zimno', 'zimno', 'cieplo', 'zimno', 'cieplo']

list_comp2 = [x for x in temp if x > 0]
print (list_comp2)                          # [12, 25, 17]

# 2 Sposob
# *******************************************************

# Brakuje czesci zadania: listy samych temperatur dodatnich
# Uwaga: korzysta ze zmiennej test z zadania 1.1.2 (3 Sposob), bez niej bedzie NameError
print(['cieplo' if x>15 else 'zimno' for x in test])   # ['zimno', 'zimno', 'zimno', 'cieplo', 'zimno', 'cieplo']

# ------------------------------------------------------------------------------
# 1.2 Pobieranie wartosci z list (indeksowanie i slicing)
# ------------------------------------------------------------------------------

owoce = ['agrest','banan','jablko','koniczyna','porzeczka']
#owoce=     0        1        2         3           4

print(owoce[0])         # agrest
print(owoce[2])         # jablko
# print(owoce[8])       # IndexError: list index out of range
print(owoce[-1])        # porzeczka
print(owoce[-3])        # jablko

liczby = [[1,2,4],[5,7,8],[9,10,12],[15,17,15]]

print(liczby[2][-1])                # 12
# print(liczby[2][8])               # IndexError: list index out of range

napisy = ['banan','Python','Agrest']
print(napisy[1][4])                 # o

zagn_gleb = [1,[2,[3,[7,[4]]]]]
print(zagn_gleb[-1][-1][-1][-1])    # [4]

# Wyciagnie wartosci (slicing)
# [start:end:step] start  --> wlacznie // end --> wylacznie

liczby = [2,6,32,8,3,7,4,6,2,9,2,67,34]
print(liczby[0:1])      # [2]  print(liczby[:1])
print(liczby[3:7])      # [8, 3, 7, 4]
print(liczby[3:18])     # slicingu poza indexem nie wywala bledu
print(liczby[:])        # cala lista  [2, 6, 32, 8, 3, 7, 4, 6, 2, 9, 2, 67, 34]
print(liczby[::2])      # [2, 32, 3, 4, 2, 2, 34]
print(liczby[::-1])     # [34, 67, 2, 9, 2, 6, 4, 7, 3, 8, 32, 6, 2]
print(liczby[2:7:-1])   # []
print(liczby[7:2:-1])   # [6, 4, 7, 3, 8]
print(liczby[-2::])     # [67, 34]

# slice()
pesel = '95042436453'
rok = slice(0,2)
miesiac = slice(2,4)
dzien = slice(4,6)

print(pesel[rok])       # 95
print(pesel[miesiac])   # 04
print(pesel[dzien])     # 24

# ##############################################################################
# ###  ZADANIA 1.2                                                           ###
# ##############################################################################

# 1.2.1: Mając tydzien = ["pon", "wt", "śr", "czw", "pt", "sob", "nd"], wyświetl pierwszy,
# ostatni i przedostatni dzień tygodnia. Dla dwóch ostatnich użyj indeksów ujemnych.

# 1 Sposob
# *******************************************************

tydzien = ["pon", "wt", "śr", "czw", "pt", "sob", "nd"]
print(f"Pierwsz: {tydzien[0]}, Ostatni: {tydzien[-1]}, Przedostatni: {tydzien[-2]}")
# Pierwsz: pon, Ostatni: nd, Przedostatni: sob

# 2 Sposob
# *******************************************************

tydzien = ["pon", "wt", "śr", "czw", "pt", "sob", "nd"]
t1=tydzien[0]
t2=tydzien[-1]
t3=tydzien[-2]
print(t1)                                   # pon
print(t2)                                   # nd
print(t3)                                   # sob

# 1.2.3: Mając oceny = [["Ala", [5, 4, 5]], ["Ola", [3, 4, 4]]], wyciągnij: imię drugiej
# uczennicy, ostatnią ocenę Ali, dwie pierwsze oceny Oli oraz pierwszą literę imienia Oli.

# 1 Sposob
# *******************************************************

oceny = [["Ala", [5, 4, 5]], ["Ola", [3, 4, 4]]]
print (f"Imie drugiej uczennicy: {oceny[1][0]}, Ostatnia ocena Ali: {oceny[0][1][-1]}, Dwie pierwsze oceny Oli: {oceny[1][1][:2]}, Pierwsza litera imienia Oli: {oceny[1][0][:1]}")
# Imie drugiej uczennicy: Ola, Ostatnia ocena Ali: 5, Dwie pierwsze oceny Oli: [3, 4], Pierwsza litera imienia Oli: O

# 2 Sposob
# *******************************************************

oceny = [["Ala", [5, 4, 5]], ["Ola", [3, 4, 4]]]
o1=oceny[-1][0]
print(o1)                                   # Ola
o2=oceny[0][-1][-1]
print(o2)                                   # 5
o3=oceny[0][1][0:2]   # BLAD: to sa oceny Ali [5, 4], dla Oli powinno byc oceny[1][1][0:2]
print(o3)                                   # [5, 4]
o4=oceny[-1][0][0]
print(o4)                                   # O

# 1.2.5*: Mając datę w formacie "2026-10-17", utwórz obiekty slice() o nazwach ROK, MIESIAC, DZIEN
# i wypisz datę w polskim formacie 17.10.2026.

data = "2026-10-17"
rok = slice(0,4)
miesiac = slice(5,7)
dzien = slice(8,10)

print (f'{data[dzien]}.{data[miesiac]}.{data[rok]}')   # 17.10.2026

# ------------------------------------------------------------------------------
# 1.3 Iterowanie po listach
# ------------------------------------------------------------------------------

owoce = ['agrest','banan','jablko']

# Prosta iteracja przez liste
for owoc in owoce:
    print(owoc)

# agrest
# banan
# jablko

# Iteracje przez liste z uzyciem enumerate()
for index,owoc in enumerate(owoce):
    print(f'{index}-{owoc}')

# 0-agrest
# 1-banan
# 2-jablko

for index,owoc in enumerate(owoce,start=1):
    print(f'{index}-{owoc}')

# 1-agrest
# 2-banan
# 3-jablko

# funkcja zip()
ceny = [3.5,2.5,8.7]
print(zip(ceny,owoce))          # <zip object at 0x7b7f077cd280>
print(list(zip(ceny,owoce)))    # [(3.5, 'agrest'), (2.5, 'banan'), (8.7, 'jablko')]

for cena,owoc in zip(ceny,owoce):
    print(f'{owoc}-{cena}zl')

# agrest-3.5zl
# banan-2.5zl
# jablko-8.7zl

# Rozpakowanie krotek
lista_krotek = [('Ala',30),('Damian',34),('Aneta',23),("Jan",13)]
# lista_krotek = [['Ala',30],['Damian',34]] --> tez

for imie,wiek in lista_krotek:
    print(f'{imie} ma {wiek} lat')

# Ala ma 30 lat
# Damian ma 34 lat
# Aneta ma 23 lat
# Jan ma 13 lat

# Pulapka
# remove()

liczby = [1,2,2,4]
for liczba in liczby:
    if liczba == 2:
                liczby.remove(2)

print(liczby)                   # [1, 2, 4]

# przesuwanie indexow, nie uzywaj remove() na iteracji

# poprawnie: nowa lista bez dwojek
liczby = [1,2,2,4]
liczby = [x for x in liczby if x != 2]
print(liczby)                   # [1, 4]

# albo petla po kopii listy ([:]), a usuwanie z oryginalu
liczby = [1,2,2,4]
for liczba in liczby[:]:
    if liczba == 2:
        liczby.remove(2)
print(liczby)                   # [1, 4]

# Pulapka 2 iteracja
# przy zipie bierze tylko do liczby indexow najmniejszej listy
owoce = ['agrest','banan','jablko','porzeczka','agrest']
ceny = [3.5,2.5,8.7]

for cena,owoc in zip(ceny,owoce):
    print(f'{owoc}-{cena}zl')

# agrest-3.5zl
# banan-2.5zl
# jablko-8.7zl

# ##############################################################################
# ###  ZADANIA 1.3                                                           ###
# ##############################################################################

# 1.3.1: Mając zakupy = ["mleko", "chleb", "masło", "jajka"], wypisz
# ponumerowaną listę zakupów zaczynając od 1 (1. mleko, 2. chleb, ...).

# 1 Sposob
# *******************************************************

zakupy = ["mleko", "chleb", "masło", "jajka"]

for index, produkt in enumerate(zakupy,start=1):
    print (f"{index}. {produkt}")
# 1. mleko
# 2. chleb
# 3. masło
# 4. jajka

# 2 Sposob
# *******************************************************

zakupy = ["mleko", "chleb", "masło", "jajka"]
for index, zak in enumerate(zakupy):
    print(f'{index+1}.{zak}')   # BLAD: brak spacji po kropce, wychodzi 1.mleko zamiast 1. mleko
# 1.mleko
# 2.chleb
# 3.masło
# 4.jajka
# Ponizsze dwie linie to dane do zadania 1.3.2, tutaj sa niepotrzebne
produkty = ["kawa", "herbata", "sok"]
ceny = [18.99, 9.50, 6.20]

# 1.3.2: Mając produkty = ["kawa", "herbata", "sok"] i ceny = [18.99, 9.50, 6.20],
# wypisz każdą parę w formacie kawa - 18.99 zł, a na końcu łączną kwotę policzoną w tej samej pętli.

produkty = ["kawa", "herbata", "sok"]
ceny = [18.99, 9.50, 6.20]
suma = 0

for produkt, cena in zip(produkty, ceny):
    print(f"{produkt} - {cena:.2f} zl")
    suma += cena

print(f"Razem: {suma:.2f} zl")
# kawa - 18.99 zl
# herbata - 9.50 zl
# sok - 6.20 zl
# Razem: 34.69 zl

# 1.3.3: Mając wyniki = [("Ala", 87), ("Ola", 92), ("Ela", 75)], rozpakuj krotki w pętli i
# wypisz tylko osoby, które zdobyły co najmniej 80 punktów.

# 1 Sposob
# *******************************************************

wyniki = [("Ala", 87), ("Ola", 92), ("Ela", 75)]

for osoba,wynik in wyniki:
    if wynik < 80:
        continue

    print (osoba)
# Ala
# Ola

# 2 Sposob
# *******************************************************

wyniki = [("Ala", 87), ("Ola", 92), ("Ela", 75)]
for imie, punkty in wyniki:
    if punkty>=80:
        print(f'{imie}')
# Ala
# Ola

# ------------------------------------------------------------------------------
# 1.4 Sprawdzanie czy element znajduje sie na liscie
# ------------------------------------------------------------------------------

produkty = ["kawa", "herbata", "sok"]

print('kawa' in produkty)                               # True
print('kawazjavy' in produkty)                          # False
print('kawazjavy' not in produkty)                      # True

# index zwrocony po wartosci z listy
print(produkty.index('kawa'))                           # 0

# print(produkty.index('kawazjavy'))                    # ValueError: list.index(x): x not in list

# bezpieczne pobranie indexow
if 'kawazjavy' in produkty:
     print(produkty.index('kawazjavy'))

# Zliczanie wystapien
litery = ['a','b','c','a','d']
print(litery.count('a'))                                # 2
print(produkty.count('kawa'))                           # 1

produkty = ["kawa", "HERBata", "sok"]

if 'herbata' in produkty:
     print('Herbata znajduje sie w produktach')         # nic sie nie wypisze, bo 'herbata' to nie to samo co 'HERBata'

if 'herbata'.lower() in [p.lower() for p in produkty]:
     print('Znaleziono herbata na liscie produktow')    # Znaleziono herbata na liscie produktow

# any() --> jakikolwiek el sie zgadza
# all() --> wszystkie sie zgadzaja
print(any('herbata' in p.lower() for p in produkty))    # True
print(all('herbata' in p.lower() for p in produkty))    # False
# Uwaga: 'herbata' in p.lower() szuka fragmentu napisu, wiec znalazloby tez 'herbatka'
# zeby sprawdzic cale slowo, uzyj ==: any(p.lower() == 'herbata' for p in produkty)

# ##############################################################################
# ###  ZADANIA 1.4                                                           ###
# ##############################################################################

# 1.4.2: Masz oceny = [5, 3, 5, 4, 5]. Wypisz, ile jest piątek, oraz indeks pierwszej czwórki.

# 1 Sposob
# *******************************************************

oceny = [5, 3, 5, 4, 5]

print (f"Ilosc 5 w liscie: {oceny.count(5)}")   # Ilosc 5 w liscie: 3
print (f"Index pierwszej 4: {oceny.index(4)}")   # Index pierwszej 4: 3

# 2 Sposob
# *******************************************************

oceny = [5, 3, 5, 4, 5]
print(oceny.count(5))                       # 3
print(oceny.index(4))                       # 3

# 1.4.3: Masz imiona = ["Ala", "OLA", "ewa"]. Sprawdź, czy jest na niej "ola"bez względu na wielkość liter.

# 1 Sposob
# *******************************************************

imiona = ["Ala", "OLA", "ewa"]

if 'ola'.lower() in [imie.lower() for imie in imiona]:
    print ("Ola jest na liscie")            # Ola jest na liscie

# 2 Sposob
# *******************************************************

imiona = ["Ala", "OLA", "ewa"]
# BLAD: 'ola' in i.lower() sprawdza fragment napisu, wiec przejdzie tez dla Viola czy Karolina
# poprawnie: print(any('ola' == i.lower() for i in imiona))
print(any('ola' in i.lower() for i in imiona))   # True

# ------------------------------------------------------------------------------
# 1.5 Modyfikowanie zawartosci listy
# ------------------------------------------------------------------------------

# append()
liczby = [10,20,30]
print(liczby)           # [10, 20, 30]
liczby.append(40)       # dodaje na sam koniec element przez nas podany
print(liczby)           # [10, 20, 30, 40]
# liczby.append(4,5)    # TypeError: list.append() takes exactly one argument (2 given)
liczby.append([4,5])
print(liczby)           # [10, 20, 30, 40, [4, 5]]

# extend()
liczby.extend([4,5])
# liczby.extend(4,5)    # TypeError: list.extend() takes exactly one argument (2 given)
print(liczby)           # [10, 20, 30, 40, [4, 5], 4, 5]
liczby.extend((4,5))
print(liczby)           # [10, 20, 30, 40, [4, 5], 4, 5, 4, 5]

# insert()
liczby.insert(0,5)
print(liczby)           # [5, 10, 20, 30, 40, [4, 5], 4, 5, 4, 5]

# poprzez index
liczby[0] = 99
# liczby[30] = 99       # IndexError: list assignment index out of range
print(liczby)           # [99, 10, 20, 30, 40, [4, 5], 4, 5, 4, 5]

liczby = [1, 2, 3, 4, 5]
liczby[1:3] = [20,30,40]
print(liczby)           # [1, 20, 30, 40, 4, 5]
liczby[1:3] = [99]
print(liczby)           # [1, 99, 40, 4, 5]
liczby[1:3] = []
print(liczby)           # [1, 4, 5]
liczby[:] = [0,0,0]
print(liczby)           # [0, 0, 0]

liczby = [1,2,3,4,5]
# liczby[::2] = [0]     # ValueError: attempt to assign sequence of size 1 to extended slice of size 3
liczby[::2] = [0,0,0]
print(liczby)           # [0, 2, 0, 4, 0]

# Usuwania
liczby = [5,10,15,99,30,40,50,60]
# remove()
liczby.remove(99)
print(liczby)           # [5, 10, 15, 30, 40, 50, 60]
# liczby.remove(99)     # ValueError: list.remove(x): x not in list
if 99 in liczby:
    liczby.remove(99)

# pop()
ostatni = liczby.pop()
print(liczby)           # [5, 10, 15, 30, 40, 50]
print(ostatni)          # 60
drugi = liczby.pop(2)
print(liczby)           # [5, 10, 30, 40, 50]
print(drugi)            # 15

pusta = []
# pusta.pop()           # IndexError: pop from empty list
if pusta:
    ostatni = pusta.pop()

# del
del liczby[0]
print(liczby)           # [10, 30, 40, 50]

cyfry = [1,2,3,4,5,6,7,8,9]
print(cyfry)            # [1, 2, 3, 4, 5, 6, 7, 8, 9]
del cyfry[1:3]
print(cyfry)            # [1, 4, 5, 6, 7, 8, 9]

#clear()
cyfry.clear()           # czyszczenie calej listy
print(cyfry)            # []

# ##############################################################################
# ###  ZADANIA 1.5                                                           ###
# ##############################################################################

# 1.5.3: Masz kolejkę kolejka = ["Ala", "Ola", "Ewa"].
# Obsłuż pierwszą osobę: usuń ją z listy i wypisz Obsługuję: Ala.

kolejka = ["Ala", "Ola", "Ewa"]

pierwsza = kolejka.pop(0)
print (kolejka)                             # ['Ola', 'Ewa']
print (f"Obsluguje: {pierwsza}")            # Obsluguje: Ala

# ------------------------------------------------------------------------------
# 1.6 Funkcje wbudowane w listy
# ------------------------------------------------------------------------------

# str funkcje wbudowane
# min / max na napisach porownuja je alfabetycznie, znak po znaku
# wielkie litery sa "mniejsze" od malych, wiec 'Zebra' bylaby przed 'ala'
str_list = ['atra','napis','suma','ala']

print(len(str_list))                            # 4
# print(sum(str_list))                          # TypeError: unsupported operand type(s) for +: 'int' and 'str'
print(min(str_list))                            # ala
print(max(str_list))                            # suma

liczby = [3,1,4,5,9,2,6]

print(len(liczby))                              # 7
print(sum(liczby))                              # 30
print(min(liczby))                              # 1
print(max(liczby))                              # 9

# any / all - sprawdzanie warunkow logicznych

print(any(x > 8 for x in liczby))               # True - jakikolwiek warunek to prawda
print(all(x > 0 for x in liczby))               # True - wszystkie spelnione

# Pulapka any / all
print(any([]))                                  # False
print(all([]))                                  # True

# sum z wyrazaniem - liczenie na petli
# x % 2 == 0 --> czy nie ma reszty z dzielenia
print(sum(x for x in liczby if x % 2 == 0))     # 12
print(sum(x > 0 for x in liczby))               # 7

# min / max z dodatkiem key
slowa = ['kot','hipopotam','pies','lis']
print(max(slowa,key=len))                       # hipopotam

# key lambda
ludzie = [('Ala',23),('Kamil',25),('Damian',46)]
print(min(ludzie,key=lambda o: o[1]))           # ('Ala', 23)
print(max(ludzie,key=lambda o: o[1]))           # ('Damian', 46)

# ##############################################################################
# ###  ZADANIA 1.6                                                           ###
# ##############################################################################

# 1.6.2: Masz temperatury = [12, -3, 7, -1, 15, 4]. Jedną linijką policz,
# ile było dni z mrozem (poniżej 0), a drugą sprawdź, czy wszystkie temperatury były poniżej 20.

# 1 Sposob
# *******************************************************

temperatury = [12, -3, 7, -1, 15, 4]
print(sum(x < 0 for x in temperatury))          # 2
print(all(x < 20 for x in temperatury))         # True

# 2 Sposob
# *******************************************************

temperatury = [12, -3, 7, -1, 15, 4]
# BLAD: sumuje mrozne temperatury (-3 + -1 = -4), a zadanie pyta o liczbe dni z mrozem
print(sum(x for x in temperatury if x < 0))     # -4
print(all(x < 20 for x in temperatury))         # True

# 1.6.3: Masz produkty = [("mleko", 3.49), ("ser", 12.99), ("chleb", 4.5)].
# Znajdź najtańszy i najdroższy produkt za pomocą min / max z key=.

produkty = [("mleko", 3.49), ("ser", 12.99), ("chleb", 4.5)]
print(f"najtanszy: {min(produkty, key=lambda p: p[1])}")   # najtanszy: ('mleko', 3.49)
print(f"najdroższy: {max(produkty, key=lambda p: p[1])}")   # najdroższy: ('ser', 12.99)

# ------------------------------------------------------------------------------
# 1.7 Sortowanie i odwracanie list
# ------------------------------------------------------------------------------

liczby = [3, 1, 4, 1, 5]
print(liczby)                           # [3, 1, 4, 1, 5]
liczby.sort()                           # --> sortuje nam oryginalna liste
print(liczby)                           # [1, 1, 3, 4, 5]
liczby.sort(reverse=True)               # --> odwrocenie kolejnosci sortowania listy
print(liczby)                           # [5, 4, 3, 1, 1]
liczby.reverse()                        # obraca kolejnosc
print(liczby)                           # [1, 1, 3, 4, 5]
nowa_lista = liczby.sort()
print(nowa_lista)                       # None

# sorted()
liczby = [3, 1, 4, 1, 5]
print(sorted(liczby))                   # [1, 1, 3, 4, 5]
print(sorted(liczby,reverse=True))      # [5, 4, 3, 1, 1]
print(liczby)                           # [3, 1, 4, 1, 5]
print(reversed(liczby))                 # <list_reverseiterator object at 0x7f3f382098d0>
print(list(reversed(liczby)))           # [5, 1, 4, 1, 3]
print(liczby)                           # [3, 1, 4, 1, 5]

# ##############################################################################
# ###  ZADANIA 1.7                                                           ###
# ##############################################################################

# 1.7.1: Masz oceny = [4, 2, 5, 3, 5]. Utwórz nową listę posortowaną rosnąco
# (oryginał ma zostać bez zmian), a potem posortuj oryginał malejąco w miejscu.

# 1 Sposob
# *******************************************************

oceny = [4, 2, 5, 3, 5]
rosn = sorted(oceny)
oceny.sort(reverse=True)
print(rosn, oceny)                          # [2, 3, 4, 5, 5] [5, 5, 4, 3, 2]

# 2 Sposob
# *******************************************************

# BLAD: nowa lista jest posortowana malejaco zamiast rosnaco,
# a oryginal nie zostal posortowany malejaco w miejscu
oceny = [4, 2, 5, 3, 5]
oceny_s=sorted(oceny, reverse=True)
print(oceny_s)                              # [5, 5, 4, 3, 2]
print(oceny)                                # [4, 2, 5, 3, 5]

# 1.7.2: Masz dni = ["pon", "wt", "śr"]. Wypisz je w odwrotnej kolejności
# na dwa sposoby: przez reversed() i przez wycinek(slicing). Oryginał ma zostać bez zmian.

# 1 Sposob
# *******************************************************

dni = ["pon", "wt", "śr"]
dni_r=list(reversed(dni))
print(dni_r)                                # ['śr', 'wt', 'pon']
dni_r2=dni[::-1]
print(dni_r2)                               # ['śr', 'wt', 'pon']

# 2 Sposob
# *******************************************************

dni = ["pon", "wt", "śr"]
dni_odwrocone = list(reversed(dni))
print(dni[::-1])                            # ['śr', 'wt', 'pon']
print(dni_odwrocone)                        # ['śr', 'wt', 'pon']
print(dni)                                  # ['pon', 'wt', 'śr']

# ------------------------------------------------------------------------------
# 1.8 Inne ciekawe funkcje i mozliwosci
# ------------------------------------------------------------------------------

# list comprehension
kwadraty = [x**2 for x in range(10)]                    # kwadraty
parzyste = [x for x in range(20) if x % 2 == 0]         # filtrowanie
pary = [(x,y) for x in range(2) for y in range(2)]      # zagniezdzone petle

# Pulapka kopiowanie list - pulapka referencji
oryginal = [1,2,3]
zla_kopia = oryginal
zla_kopia.append(4)
print(oryginal)                                         # [1, 2, 3, 4]

dobra_kopia = oryginal.copy()
dobra_kopia.append(99)
print(oryginal)                                         # [1, 2, 3, 4]

a = [1, 2]
b = a
c = a.copy()
print(a == c , a is c)                                  # True False
# True --> operator == daje nam porownanie wartosci # False --> porownanie obiektu, czy to jest ten sam obiekt
print(a is b)                                           # True --> ten sam obiekt

# zwykle copy na zagniezdzonej liscie nie zadziala
import copy

oryginal = [[1, 2],[3, 4]]
plytka = oryginal.copy()
plytka[0].append(99)
print(oryginal)                                         # [[1, 2, 99], [3, 4]]

gleboka = copy.deepcopy(oryginal)
gleboka[1].append(5)
print(oryginal)                                         # [[1, 2, 99], [3, 4]]
print(gleboka)                                          # [[1, 2, 99], [3, 4, 5]]

# sortowanie po kluczu --> key
slowa = ['banan','ala','wisnia']
slowa.sort(key=len)
print(slowa)                                            # ['ala', 'banan', 'wisnia']

# lambda w sort
ludzie = [('Alicja',17),('Adam',15),('Rafal',27)]
ludzie.sort(key=lambda osoba: osoba[1])
print(ludzie)                                           # [('Adam', 15), ('Alicja', 17), ('Rafal', 27)]

# metody na znakach przy sortowaniu
imiona = ['ola','Ewa','ala','Bartek']
print(sorted(imiona))                                   # ['Bartek', 'Ewa', 'ala', 'ola']
print(sorted(imiona,key=str.lower))                     # ['ala', 'Bartek', 'Ewa', 'ola']
# print(sorted(imiona,key=str.lower()))                 # TypeError: unbound method str.lower() needs an argument

# kilka kryteriow
osoby= [('Alicja',50),('Adam',15),('Rafal',27)]
print(sorted(osoby, key=lambda o: (-o[1], o[0])))       # [('Alicja', 50), ('Rafal', 27), ('Adam', 15)]

# ##############################################################################
# ###  ZADANIA 1.8                                                           ###
# ##############################################################################

# 1.8.3: Masz grafik szablon = [["pon", 0], ["wt", 0]]. Zrób kopię, w kopii
# ustaw godziny poniedziałku na 8 i sprawdź, czy szablon się zmienił. Najpierw użyj .copy(),
# potem copy.deepcopy().

# 1 Sposob
# *******************************************************

szablon = [["pon", 0], ["wt", 0]]
wersja1=szablon.copy()
wersja1[0][1]=8
print(wersja1, szablon)                                 # [['pon', 8], ['wt', 0]] [['pon', 8], ['wt', 0]]  szablon tez sie zmienil

# 2 Sposob
# *******************************************************

import copy
szablon = [["pon", 0], ["wt", 0]]
wersja2=copy.deepcopy(szablon)
wersja2[0][1]=8
print(wersja2, szablon)                                 # [['pon', 8], ['wt', 0]] [['pon', 0], ['wt', 0]]  szablon bez zmian

# ==============================================================================
# 2. SLOWNIKI
# ==============================================================================

# ------------------------------------------------------------------------------
# 2.1 Tworzenie slownikow
# ------------------------------------------------------------------------------

pusty = {}
osoba = {
     "imie":'Ala',
     "wiek":25,
     "miasto":"Krakow"
}
print(pusty)                                # {}
print(osoba)                                # {'imie': 'Ala', 'wiek': 25, 'miasto': 'Krakow'}

# z funkcji dict()
osoba2 = dict(imie='Ola',wiek=25)
print(osoba2)                               # {'imie': 'Ola', 'wiek': 25}

# ze sparowanych list (zip())
klucze = ["a","b","c"]
wartosci = [1, 2, 3]
slownik = dict(zip(klucze,wartosci))
print(slownik)                              # {'a': 1, 'b': 2, 'c': 3}

# dict comprehension
ceny = {'chleb': 4, "maslo":8, "ser":12}
drogie = {k:v for k, v in ceny.items() if v > 5}
odwrocony = {v:k for k, v in ceny.items()}
print(drogie)                               # {'maslo': 8, 'ser': 12}
print(odwrocony)                            # {4: 'chleb', 8: 'maslo', 12: 'ser'}

# dict.fromkeys - wiele kluczy z ta sama wartoscia
print(dict.fromkeys(["a","b","c"],0))       # {'a': 0, 'b': 0, 'c': 0}

# Pulapka, klucze sa unikalne, powtorzenie nadpisuje wartosc kluczowi
d = {"a":1 , "b": 2 , "a":99}
print(d)                                    # {'a': 99, 'b': 2}

# Pulapka, odwrocenie przez unikalnosc kluczy ucielo jedna osobe
oceny = {"Ala":5, "Ola":4,"Ela":5}
odwrocony = {v:k for k, v in oceny.items()}
print(odwrocony)                            # {5: 'Ela', 4: 'Ola'}

# ##############################################################################
# ###  ZADANIA 2.1                                                           ###
# ##############################################################################

# 2.1.2: Masz imiona = ["Ala", "Ola", "Ela"] i wiek = [30, 25, 35].
# Zrób z nich słownik imię --> wiek jedną linijką.

imiona = ["Ala", "Ola", "Ela"]
wiek = [30, 25, 35]

print(dict(zip(imiona,wiek)))               # {'Ala': 30, 'Ola': 25, 'Ela': 35}

# 2.1.3: Z listy ["kot", "słoń", "hipopotam"] utwórz słownik słowo --> długość słowa.

# 1 Sposob
# *******************************************************

lista_zwierzat = ["kot", "słoń", "hipopotam"]
print({slowo: len(slowo) for slowo in lista_zwierzat})     # {'kot': 3, 'słoń': 4, 'hipopotam': 9}

# 2 Sposob
# *******************************************************

lista_zwierzat = ["kot", "słoń", "hipopotam"]
dlugosc_slowa = []

for lista in lista_zwierzat:
    value = len(lista)
    dlugosc_slowa.append(value)

print (dict(zip(lista_zwierzat, dlugosc_slowa)))   # {'kot': 3, 'słoń': 4, 'hipopotam': 9}

# ------------------------------------------------------------------------------
# 2.2 Pobieranie wartosci ze slownikow
# ------------------------------------------------------------------------------

osoba = {"imie":'Ala',"wiek":25,"miasto":"Krakow"}

print(osoba['imie'])                        # Ala
# print(osoba['telefon'])                   # KeyError: 'telefon'

# bezpieczne pobranie --> get()
print(osoba.get("telefon"))                 # None
print(osoba.get("telefon", 'brak'))         # brak

# Iterowanie

for klucz in osoba:                         # iterowanie przez klucze
    print(klucz)

for klucz in osoba.keys():                  # iterowanie przez klucze
    pass

# imie
# wiek
# miasto

for wartosc in osoba.values():
    print(wartosc)

# Ala
# 25
# Krakow

for klucz,wartosc in osoba.items():
    print(f'{klucz} - {wartosc}')

# imie - Ala
# wiek - 25
# miasto - Krakow

dane = {"imie":'Ala',"wiek":25,"adres":{"miasto":"Krakow",'kod_pocztowy':'21-143'}}

print(dane['adres']['miasto'])              # Krakow
print(dane.get("praca", {}).get("firma"))   # None

# Pulapka
osoba = {"imie":'Ala',"wiek":25}
print('Ala' in osoba)                       # False --> bo sprawdza po kluczach
print('Ala' in osoba.values())              # True

# Pulapka .get() --> falszywe wartosci moga zaburzyc dzialanie get --> 0, "", [], None
konto = {'saldo': 0}
if konto.get('saldo'):
    print('Jest saldo')
else:
    print('Brak salda')                     # Brak salda

# ##############################################################################
# ###  ZADANIA 2.2                                                           ###
# ##############################################################################

# 2.2.2: Masz firma = {"nazwa": "ABC", "szef": {"imie": "Jan", "kontakt": {"email": "jan@abc.pl"}}}. Wypisz e-mail szefa.
# Potem bezpiecznie pobierz imię księgowej (klucza "ksiegowa" nie ma), ma się wypisać brak.

# 1 Sposob
# *******************************************************

firma = {"nazwa": "ABC", "szef": {"imie": "Jan", "kontakt": {"email": "jan@abc.pl"}}}

print(firma.get('szef', {}).get('kontakt', {}).get('email'))   # jan@abc.pl
print(firma.get('ksiegowa', {}).get('imie', 'brak'))           # brak

# 2 Sposob
# *******************************************************

firma = {"nazwa": "ABC", "szef": {"imie": "Jan", "kontakt": {"email": "jan@abc.pl"}}}

print (firma.get('szef', {}).get('kontakt',{}).get('email'))   # jan@abc.pl
# BLAD: sprawdza tylko klucz ksiegowa, a nie pobiera jej imienia
# gdyby ksiegowa byla w slowniku, wypisalby sie caly jej slownik zamiast imienia
print (firma.get('ksiegowa', 'Brak'))       # Brak

# ------------------------------------------------------------------------------
# 2.3 Modyfikacja zawartosci slownikow
# ------------------------------------------------------------------------------

osoba = {"imie": "Ala", "wiek": 30}
print(osoba)                                # {'imie': 'Ala', 'wiek': 30}
osoba['miasto'] = 'Krakow'
print(osoba)                                # {'imie': 'Ala', 'wiek': 30, 'miasto': 'Krakow'}
osoba['miasto'] = 'Warszawa'
print(osoba)                                # {'imie': 'Ala', 'wiek': 30, 'miasto': 'Warszawa'}
osoba['wiek'] = 25
print(osoba)                                # {'imie': 'Ala', 'wiek': 25, 'miasto': 'Warszawa'}
# setdefault() --> zapisuje tylko jesli nie istnieje
osoba.setdefault("miasto",'Lodz')
print(osoba)                                # {'imie': 'Ala', 'wiek': 25, 'miasto': 'Warszawa'}
osoba.setdefault('kod_pocztowy','00-234')
print(osoba)                                # {'imie': 'Ala', 'wiek': 25, 'miasto': 'Warszawa', 'kod_pocztowy': '00-234'}
# update() --> powtorzenie klucza nadpisuje oryginalna zawarosc
# wiele wartosci w jednym dodaniu
osoba.update({'wiek':68,'telefon':'997886775'})
print(osoba)                                # {'imie': 'Ala', 'wiek': 68, 'miasto': 'Warszawa', 'kod_pocztowy': '00-234', 'telefon': '997886775'}

# zmiana nazwy klucza
osoba['miejscowosc'] = osoba.pop('miasto')
print(osoba)                                # {'imie': 'Ala', 'wiek': 68, 'kod_pocztowy': '00-234', 'telefon': '997886775', 'miejscowosc': 'Warszawa'}
# usuwanie
osoba = {"imie": "Ala", "wiek": 32, "telefon": "123", "email": "ala@x.pl"}
print(osoba)                                # {'imie': 'Ala', 'wiek': 32, 'telefon': '123', 'email': 'ala@x.pl'}
wiek = osoba.pop('wiek')
print(osoba)                                # {'imie': 'Ala', 'telefon': '123', 'email': 'ala@x.pl'}
print(wiek)                                 # 32
# pesel = osoba.pop('telefonss')            # KeyError: 'telefonss'
pesel = osoba.pop('telefonss', None)
print(pesel)                                # None

# del
del osoba['telefon']
print(osoba)                                # {'imie': 'Ala', 'email': 'ala@x.pl'}

# popitem()
ostatni = osoba.popitem()
print(ostatni)                              # ('email', 'ala@x.pl')
print(osoba)                                # {'imie': 'Ala'}

# clear()
osoba.clear()
print(osoba)                                # {}

# ##############################################################################
# ###  ZADANIA 2.3                                                           ###
# ##############################################################################

# 2.3.1: Masz profil = {"login": "ala", "haslo": "1234"}. Zmień hasło na "qwerty",
# jednym update() dodaj e-mail i miasto, a na koniec zmień nazwę klucza "login" na "uzytkownik".

profil = {"login": "ala", "haslo": "1234"}
profil["haslo"] = "qwerty"
profil.update(email="ala@poczta.pl", miasto="Gdansk")
profil["uzytkownik"] = profil.pop("login")
print(profil)
# {'haslo': 'qwerty', 'email': 'ala@poczta.pl', 'miasto': 'Gdansk', 'uzytkownik': 'ala'}

# 2.3.2: Masz koszyk = {"chleb": 4, "mleko": 3, "masło": 8}. Usuń mleko i wypisz jego cenę.
# Potem spróbuj usunąć "ser" tak, żeby program nie wywalił się błędem. Na koniec wypisz sumę koszyka.

koszyk = {"chleb": 4, "mleko": 3, "maslo": 8}
cena = koszyk.pop("mleko")
print(f"Usunieto mleko za {cena} zl")       # Usunieto mleko za 3 zl
print(koszyk.pop("ser", None))              # None, bez KeyError
print(sum(koszyk.values()))                 # 12

# ==============================================================================
# 3. POWROT DO FUNKCJI
# ==============================================================================

def moja_funkcja(a,b,imie='ala'):
    print('dsfsdf')
    return 6

# ------------------------------------------------------------------------------
# 3.1 *args
# ------------------------------------------------------------------------------

# zbiera wszystkie dodatkowe argumenty  wrzuca je do krotki

# *reszta,*liczby,*zawartosc
def suma(*args):
    print(args)
    return sum(args)

print(suma(1,2,3))                          # (1, 2, 3), potem 6
print(suma(1,2,3,5,4,6))                    # (1, 2, 3, 5, 4, 6), potem 21
print(suma())                               # (), potem 0

# rozpakowanie listy do argumentow
liczby = [10,20,30]
print(suma(*liczby))                        # (10, 20, 30), potem 60

# argument przed *args - funkcja potrzebuje co najmniej jednego argumentu
def maksimum(pierwsza, *reszta):
    wynik = pierwsza
    for x in reszta:
        if x > wynik:
            wynik = x
    return wynik

# print(maksimum())                         # TypeError: maksimum() missing 1 required positional argument: 'pierwsza'
print(maksimum(7))                          # 7
print(maksimum(7,9,20,4,50,7))              # 50

# parametr domyslny z *args dajemy ZA *args

def polacz(*slowa, sep=" "):
    return sep.join(slowa)

print(polacz('ala','ma','kota'))            # ala ma kota
print(polacz('ala','ma','kota', sep='-'))   # ala-ma-kota
print(1,2,3,sep='-')                        # 1-2-3

# ##############################################################################
# ###  ZADANIA 3.1                                                           ###
# ##############################################################################

# 3.1.1: Napisz funkcję iloczyn(*liczby), która
# mnoży wszystkie przekazane liczby. Dla
# wywołania bez argumentów ma zwrócić 1.

# 1 Sposob
# *******************************************************

def iloczyn(*liczby):
    wynik = 1
    for liczba in liczby:
        wynik *= liczba

    return wynik

print(iloczyn(2, 3, 4))                     # 24
print(iloczyn(5, 10))                       # 50
print(iloczyn(7))                           # 7
print(iloczyn())                            # 1

# 2 Sposob
# *******************************************************

def iloczyn(*args):
    wynik=1
    for x in args:
        wynik=wynik*x
    return wynik
print(iloczyn())                            # 1
print(iloczyn(1,2,3))                       # 6

# 3.1.2: Masz wymiary = [4, 8, 15]. Policz ich iloczyn funkcją z 3.1.1.
# Co się stanie, gdy zapomnisz o gwiazdce? Dlaczego nie ma błędu?

wymiary = [4, 8, 15]
print (iloczyn(*wymiary))                   # 480
print (iloczyn(wymiary))                    # [4, 8, 15]
# bez gwiazdki funkcja dostaje jeden argument: cala liste, wiec liczby = ([4, 8, 15],)
# petla wykonuje sie raz: 1 * [4, 8, 15] daje te sama liste, dlatego nie ma bledu, ale wynik jest zly

# 3.1.3: Napisz funkcję srednia(pierwsza, *reszta), która liczy średnią
# z podanych liczb. Wywołanie bez żadnej liczby ma kończyć się błędem już
# przy wywołaniu, a nie dzieleniem przez zero.

def srednia(pierwsza, *reszta):
    return (pierwsza + sum(reszta)) / (1 + len(reszta))

print(srednia(4, 5, 6))                     # 5.0
print(srednia(7))                           # 7.0
# srednia()                                 # TypeError: srednia() missing 1 required positional argument: 'pierwsza'

# 3.1.4: Napisz funkcję zakupy(*produkty, sep=", "), która zwraca napis
# z produktami połączonymi separatorem. Wywołaj ją raz z domyślnym separatorem, raz z " | ".

def zakupy(*produkty, sep=", "):
    return sep.join(produkty)
print(zakupy("a","b","c"))                  # a, b, c
print(zakupy("a","b","c", sep=" | "))       # a | b | c

# ------------------------------------------------------------------------------
# 3.2 **kwargs
# ------------------------------------------------------------------------------

# zbiera dodatkowe argumenty nazwane do slownika

def opisz(**kwargs):
    for klucz, wartosc in kwargs.items():
        print(f'{klucz}: {wartosc}')

opisz(imie='Ala', wiek=30, miasto="Warszawa")

# imie: Ala
# wiek: 30
# miasto: Warszawa

# kolejnosc
def funkcja(a, b, *args,sep='', **kwargs):
    print(a,b)                              # zwykle argumenty
    print(args)                             # args to krotka z reszty pozycyjnych
    print(sep)                              # zwykly domyslny
    print(kwargs)                           # slownik reszta nazwanych

funkcja(1,2,3,4,5,6,sep='-',imie='Jan',wiek=30,telefon='987675743')
# 1 2
# (3, 4, 5, 6)
# -
# {'imie': 'Jan', 'wiek': 30, 'telefon': '987675743'}

def polacz_z_baza(**opcje):
    host = opcje.get("host","localhost")
    port = opcje.get("port",5432)
    return f'{host}:{port}'

def powitaj(imie,wiek):
    return f'Czesc {imie}, masz {wiek} lat'

dane = {"imie":"Ala","wiek":30}
print(powitaj(**dane))                      # Czesc Ala, masz 30 lat

# ##############################################################################
# ###  ZADANIA 3.2                                                           ###
# ##############################################################################

# 3.2.2: Napisz funkcję zamowienie(produkt, **opcje),
# która zwraca napis kawa x2, rabat 10%. Jeśli nie podano ilosc,
# przyjmij 1, a jeśli nie podano rabat, przyjmij 0.

def zamowienie(produkt, **opcje):
    ilosc = opcje.get("ilosc", 1)
    rabat = opcje.get("rabat", 0)
    return f"{produkt} x{ilosc}, rabat {rabat}%"

print(zamowienie("kawa"))                       # kawa x1, rabat 0%
print(zamowienie("kawa", ilosc=2, rabat=10))    # kawa x2, rabat 10%

# 3.2.3: Masz funkcję powitaj(imie, wiek) i
# słownik osoba = {"imie": "Ala", "wiek": 30}.
# Wywołaj funkcję, przekazując słownik jedną zmienną.
# Co się stanie dla {"imie": "Ala", "miasto": "Kraków"}?

def powitaj(imie, wiek):
    return f"Czesc {imie}, masz {wiek} lat"

osoba = {"imie": "Ala", "wiek": 30}
print(powitaj(**osoba))                         # Czesc Ala, masz 30 lat

# powitaj(**{"imie": "Ala", "miasto": "Krakow"})
# TypeError: powitaj() got an unexpected keyword argument 'miasto'

# ------------------------------------------------------------------------------
# 3.3 Funkcja wewnatrz funkcji i funkcja zwracajaca funkcje
# ------------------------------------------------------------------------------

def zewnetrzna(x):
    def wewnetrzna(y):
        return y *2
    return wewnetrzna(x) + 1

print(zewnetrzna(5))                            # 11

# praktyczne uzycie

def raport(oceny):
    def srednia(lista):
        return sum(lista) / len(lista)
    return f'Srednia: {srednia(oceny):.2f}'     # :.2f formatuje liczbe do 2 miejsc po przecinku
# round(4.6556546,2)  daje 4.66, czyli zaokragla liczbe i zwraca liczbe,
# a :.2f nie zmienia liczby, tylko pokazuje ja w napisie z 2 miejscami po przecinku

print(raport([5,4,3]))                          # Srednia: 4.00

# funkcja zwracajaca funkcje + domkniecie (closure)
def potega(n):
    def wewnetrzna(x):
        return x ** n
    return wewnetrzna

kwadrat = potega(2)
szescian = potega(3)

print(potega(2)(5))                             # 25
print(kwadrat(5))                               # 25
print(kwadrat(10))                              # 100
print(potega(3)(5))                             # 125
print(szescian(5))                              # 125
print(szescian(10))                             # 1000

# Pulapka # nonlocal
"""
def licznik():
    stan = 0
    def zwieksz():
        # UnboundLocalError: cannot access local variable 'stan' where it is not associated with a value
        stan += 1                               # += --> nic innego jak dodanie 1 do wyniku (stan = stan + 1)
        return stan
    return zwieksz

klik = licznik()
klik()
"""

def licznik():
    stan = 0
    def zwieksz():
        nonlocal stan
        stan += 1
        return stan
    return zwieksz

klik = licznik()
print(klik(),klik(),klik())                     # 1 2 3

drugiklik = licznik()
print(drugiklik())                              # 1

# ##############################################################################
# ###  ZADANIA 3.3                                                           ###
# ##############################################################################

# 3.3.1: Napisz funkcję powitanie(jezyk), która dla "pl" zwraca funkcję witającą
# Cześć, Ala!, a dla "en", Hello, Ala!.

# 1 Sposob
# *******************************************************

def powitanie(jezyk):
    slowo = {"pl": "Czesc", "en": "Hello"}[jezyk]
    def przywitaj(imie):
        return f"{slowo}, {imie}!"
    return przywitaj

po_polsku = powitanie("pl")
print(po_polsku("Ala"))                         # Czesc, Ala!
print(powitanie("en")("Ala"))                   # Hello, Ala!

# 2 Sposob
# *******************************************************

# Uwaga: imie Ala jest wpisane na sztywno, a dla innego jezyka niz pl i en funkcja zwraca None
def powitanie(jezyk):
    def polski():
        return "Cześć, Ala!"

    def angielski():
        return "Hello, Ala!"

    if jezyk == "pl":
        return polski
    elif jezyk == "en":
        return angielski

funkcja_pl = powitanie("pl")
funkcja_en = powitanie("en")
print(funkcja_pl())                             # Cześć, Ala!
print(funkcja_en())                             # Hello, Ala!

# 3.3.3: Napisz skarbonka(), która zwraca funkcję wplac(kwota).
# Każda wpłata ma dodawać się do salda, a funkcja ma zwracać aktualne saldo.

def skarbonka():
    saldo = 0
    def wplac(kwota):
        nonlocal saldo
        saldo += kwota
        return saldo
    return wplac
test= skarbonka()
print( test(10), test(55), test(100))           # 10 65 165

# ------------------------------------------------------------------------------
# 3.4 Funkcja jako argument funkcji
# ------------------------------------------------------------------------------

def zastosuj(funkcja,wartosc):
    return funkcja(wartosc)

def kwadrat(x):
    return x ** 2

# print(zastosuj(kwadrat(), 5 ))            # TypeError: kwadrat() missing 1 required positional argument: 'x'
# print(zastosuj(kwadrat(5),5))             # TypeError: 'int' object is not callable
print(zastosuj(kwadrat,5))                  # 25
print(zastosuj(len,"Python"))               # 6

# Uzycie funkcji wbudowanych typowo do list
temperatury = [12, 18, 21, 15]

def raport(dane,funkcja):
    return f'{funkcja.__name__}: {funkcja(dane)}'

print(raport(temperatury, max))             # max: 21
print(raport(temperatury, min))             # min: 12
print(raport(temperatury, sum))             # sum: 66
print(raport(temperatury, len))             # len: 4
print(raport(temperatury, sorted))          # sorted: [12, 15, 18, 21]

operacje = {'najwyzsza': max, 'najnizsza': min, 'suma':sum}
for opis, f in operacje.items():
    print(opis, f(temperatury))

# najwyzsza 21
# najnizsza 12
# suma 66

# ##############################################################################
# ###  ZADANIA 3.4                                                           ###
# ##############################################################################

# 3.4.4: Napisz funkcję filtruj(lista, warunek),
# która zostawia tylko elementy, dla których warunek(x) zwraca True.
# Sprawdź z własną funkcją czy_parzysta na [1, 2, 3, 4, 5] i porównaj z wbudowanym filter().

def filtruj(lista, warunek):
    return [x for x in lista if warunek(x)]

def czy_parzysta(x):
    return x % 2 == 0

lista = [1, 2, 3, 4, 5]

print(filtruj(lista, czy_parzysta))         # [2, 4]
print(list(filter(czy_parzysta, lista)))    # [2, 4]

# ------------------------------------------------------------------------------
# 3.5 Rekurencja
# ------------------------------------------------------------------------------

# Matrioszki
# Rekurencja dziala jak matrioszki: zeby dostac sie do najmniejszej lalki,
# otwierasz kolejne lalki schowane jedna w drugiej. Kazda jest mniejsza od poprzedniej,
# a najmniejszej nie da sie juz otworzyc, to jest moment STOP (warunek bazowy).
# Potem zamykasz lalki w odwrotnej kolejnosci, od najmniejszej do najwiekszej.

def otworz_matrioszke(rozmiar):
    if rozmiar == 1:                        # warunek bazowy, najmniejsza lalka
        print('Najmniejsza matrioszka, nie da sie jej otworzyc')
        return
    print(f'Otwieram matrioszke nr {rozmiar}')
    otworz_matrioszke(rozmiar - 1)          # krok rekurencyjny, mniejsza lalka
    print(f'Zamykam matrioszke nr {rozmiar}')

otworz_matrioszke(3)
# Otwieram matrioszke nr 3
# Otwieram matrioszke nr 2
# Najmniejsza matrioszka, nie da sie jej otworzyc
# Zamykam matrioszke nr 2
# Zamykam matrioszke nr 3

# Rekurencja musi posiadac dwa elementy:
# * warunek bazowy, najprostszy przypadek --> komende STOP
# * krok rekurencyjny  wywolanie samej siebie z argumentem blizszym warunku bazowego

# Silnia
# 5! = 5 x 4 x 3 x 2 x 1 = 120

def silnia(n):
    if n <= 1:                              # warunek bazowy
        return 1
    return n * silnia(n-1)                  # krok rekurencyjny

print(silnia(5))                            # 120

# rekurencja bez warunku bazowego napotyka zabezpieczenie python i wywala nam blad
"""
def w_nieskonczosc(n):
    return w_nieskonczosc(n+1)

# w_nieskonczosc(0)                         # RecursionError: maximum recursion depth exceeded
"""

# Fibonacci
# 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55 ...

def fib(n):
    if n < 2:                               # warunek bazowy
        return n
    return fib(n-1) + fib(n-2)

n = 10

print(fib(n))                               # 55

# ##############################################################################
# ###  ZADANIA 3.5                                                           ###
# ##############################################################################

# 3.5.1: Napisz rekurencyjną funkcję suma_cyfr(n), która zwraca sumę cyfr liczby całkowitej n
# (bez pętli i bez zamiany na napis). Na przykład dla 1234 wynik to 1 + 2 + 3 + 4 = 10.

# Oczekiwany wynik:
# print(suma_cyfr(1234))   # 10
# print(suma_cyfr(7))      # 7
# print(suma_cyfr(9005))   # 14

def suma_cyfr(n):
    if n < 10:                              # warunek bazowy, jedna cyfra
        return n
    return n % 10 + suma_cyfr(n // 10)      # ostatnia cyfra + suma reszty

print(suma_cyfr(1234))                      # 10
print(suma_cyfr(7))                         # 7
print(suma_cyfr(9005))                      # 14

# jak to sie liczy krok po kroku:
# suma_cyfr(1234) = 4 + suma_cyfr(123)
#                 = 4 + 3 + suma_cyfr(12)
#                 = 4 + 3 + 2 + suma_cyfr(1)
#                 = 4 + 3 + 2 + 1 = 10

# ------------------------------------------------------------------------------
# 3.6 Optymalizacja funkcji przez cache
# ------------------------------------------------------------------------------

# @lru_cache zapamietuje wyniki funkcji dla danych argumentow
# drugie wywolanie z tymi samymi argumentami nie liczy od nowa, tylko bierze wynik z pamieci
# LRU = Least Recently Used, czyli "najdawniej uzywany" (szczegoly przy maxsize nizej)
# znak @ nad funkcja oznacza, ze to jest dekorator

from functools import lru_cache

@lru_cache(maxsize=None)                    # maxsize = limit zapamietanych wynikow, None = bez limitu
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

print(fib(40))                              # 102334155

# sprawdzenie statystyk cache
print(fib.cache_info())                     # CacheInfo(hits=38, misses=41, maxsize=None, currsize=41)
# misses=41   tyle razy wyniku nie bylo w pamieci i funkcja liczyla od nowa (fib(0) ... fib(40))
# hits=38     tyle razy wynik byl juz w pamieci i zostal z niej wziety
# maxsize     limit pamieci, None = bez limitu
# currsize    ile wynikow siedzi teraz w pamieci
# razem 79 wywolan, a bez cache fib(40) wywolalby sie ponad 300 milionow razy

# maxsize z liczba: po przekroczeniu limitu wylatuje wynik najdawniej uzywany
@lru_cache(maxsize=2)
def kwadrat_limit(x):
    print(f'Liczę {x}')
    return x * x

kwadrat_limit(1)                            # Liczę 1
kwadrat_limit(2)                            # Liczę 2
kwadrat_limit(3)                            # Liczę 3   (wynik dla 1 wylatuje z pamieci)
kwadrat_limit(1)                            # Liczę 1   (liczy od nowa)
print(kwadrat_limit.cache_info())           # CacheInfo(hits=0, misses=4, maxsize=2, currsize=2)

# pomiar czasu
import time

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

def fib_zwykly(n):
    if n < 2:
        return n
    return fib_zwykly(n-1) + fib_zwykly(n-2)

start = time.perf_counter()
fib_zwykly(30)
bez_cache = time.perf_counter() - start

start = time.perf_counter()
fib(30)
z_cache = time.perf_counter() - start

print(f'Bez cache: {bez_cache:.6f} s')      # Bez cache: 0.440961 s   (czasy zaleza od komputera)
print(f'Z cache:   {z_cache:.6f} s')        # Z cache:   0.000047 s
print(f'Z cache szybciej {bez_cache / z_cache:.0f} razy')   # Z cache szybciej ok. 9400 razy

# functools.cache (od Pythona 3.9) to krotszy zapis tego samego co lru_cache(maxsize=None)
from functools import cache

@cache
def fib_cache(n):
    if n < 2:
        return n
    return fib_cache(n-1) + fib_cache(n-2)

print(fib_cache(40))                        # 102334155

# @lru_cache bez nawiasow dziala od Pythona 3.8, wtedy maxsize=128
# w starszym kodzie zobaczysz @lru_cache() z nawiasami albo @lru_cache(maxsize=...)

# Pulapka 1: argumenty musza byc niezmienne (hashowalne)
# liczy sie tez zawartosc: krotka z lista w srodku, np. (1, [2]), tez da TypeError
@lru_cache
def suma_cache(liczby):
    return sum(liczby)

# print(suma_cache([1,2,3]))                # TypeError: unhashable type: 'list'
print(suma_cache((1,2,3)))                  # 6   krotka dziala, lista nie

# Pulapka 2: cache tylko dla przewidywalnych funkcji
# ten sam argument musi zawsze dawac ten sam wynik (bez losowania, czasu, odczytu z bazy)
import random

@lru_cache
def rzut_kostka():
    return random.randint(1,6)

print(rzut_kostka(), rzut_kostka(), rzut_kostka())   # np. 4 4 4   losuje tylko raz, potem zwraca to samo

# ##############################################################################
# ###  ZADANIA 3.6                                                           ###
# ##############################################################################

# 3.6.1: Dodaj cache do funkcji poniżej i wywołaj kwadrat(4), kwadrat(4), kwadrat(5).
# Ile razy wypisze się Liczę...? Sprawdź cache_info().

# bez cache
def kwadrat(x):
    print("Liczę...")
    return x * x

print(kwadrat(4))                           # Liczę...  16
print(kwadrat(4))                           # Liczę...  16
print(kwadrat(5))                           # Liczę...  25

# z cache
@lru_cache
def kwadrat(x):
    print("Liczę...")
    return x * x

print(kwadrat(4))                           # Liczę...  16
print(kwadrat(4))                           # 16   wynik z pamieci, bez Liczę...
print(kwadrat(5))                           # Liczę...  25
print(kwadrat.cache_info())                 # CacheInfo(hits=1, misses=2, maxsize=128, currsize=2)

# bez @lru_cache Liczę... wypisze sie 3 razy (kwadrat(4) liczony dwa razy),
# z @lru_cache tylko 2 razy, bo drugie kwadrat(4) bierze wynik z pamieci
