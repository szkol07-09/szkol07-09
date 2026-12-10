# Pakiety

# 1 Krok plik main.py i importowanie bibliotek

# projekt/
# └── main.py

import math    # cala biblioteka
print(math.pi) # 3.141592653589793

import math as m  # cala biblioteka z aliasem
print(m.pi)       # 3.141592653589793

from math import *
# importuje wszystkie publiczne nazwy z math (bez tych zaczynajacych sie od _)

from math import pi, sqrt # tylko wybrane nazwy (pi to stala, sqrt to funkcja)
print(sqrt(16))  # 4.0
print(pi)        # 3.141592653589793

from math import pi as liczba_pi, sqrt as pierwiastek
print(liczba_pi)       # 3.141592653589793
print(pierwiastek(16)) # 4.0

# 2 Krok wlasne moduly

# projekt/
# ├── main.py
# ├── modul1.py
# └── modul2.py

import modul1
modul1.funkcja_modul1()

import modul2 as m2
m2.funkcja_modul2()

from modul1 import funkcja_modul1
funkcja_modul1()

# 3 Krok if __name__=='__main__' --> wywolanie kodu tylko i wylacznie przy uruchomieniu tego pliku
# w modul1.py na dole dopisalismy:
# if __name__=='__main__':
#     print('Test modulu:')
#     funkcja_modul1()
# python modul1.py --> wykona sie test, bo __name__ to '__main__'
# import modul1 w main.py --> test sie nie wykona, bo __name__ to 'modul1'

# 4 Krok Pakiet
# plik __init__.py robi z folderu pakiet i wykonuje sie przy pierwszym imporcie pakietu

# projekt/
# ├── main.py
# ├── modul1.py
# ├── modul2.py
# └── pakiet/
#     ├── __init__.py                <-- na razie pusty
#     ├── modul_pakietu1.py
#     └── modul_pakietu2.py
# w repo __init__.py jest juz wypelniony, bo tak wyglada po KROKU 6

import pakiet.modul_pakietu1
pakiet.modul_pakietu1.funkcja_pakietu1() # [pakiet/modul_pakietu1] funkcja_pakietu1 dziala

from pakiet.modul_pakietu2 import funkcja_pakietu2
funkcja_pakietu2()

# 5 Krok Pakiet zagniezdzony i dlugi import

# projekt/
# ├── main.py
# ├── modul1.py
# ├── modul2.py
# └── pakiet/
#     ├── __init__.py
#     ├── modul_pakietu1.py
#     ├── modul_pakietu2.py
#     └── pakiet_zagniezdzony/       <-- pakiet w pakiecie
#         ├── __init__.py            <-- na razie pusty
#         └── modul_pakietu_zagn.py

from pakiet.pakiet_zagniezdzony.modul_pakietu_zagn import funkcja_pakietu_zagn
funkcja_pakietu_zagn()

# 6 Krok skracanie przez dwa __init__.py i __all__
# zmiany w __init__.py w pakiecie i podpakiecie

# w pakiet_zagniezdzony/__init__.py dopisalismy:
# from .modul_pakietu_zagn import funkcja_pakietu_zagn
# __all__ = ['funkcja_pakietu_zagn']

# w pakiet/__init__.py dopisalismy:
# from .modul_pakietu1 import funkcja_pakietu1
# from .modul_pakietu2 import funkcja_pakietu2
# from .pakiet_zagniezdzony import funkcja_pakietu_zagn
# __all__ = ["funkcja_pakietu1", "funkcja_pakietu2", "funkcja_pakietu_zagn"]

# dzieki temu zamiast dlugiego
# from pakiet.pakiet_zagniezdzony.modul_pakietu_zagn import funkcja_pakietu_zagn
# wystarczy krotko
# from pakiet import funkcja_pakietu_zagn

from pakiet import funkcja_pakietu1, funkcja_pakietu2, funkcja_pakietu_zagn
funkcja_pakietu1()
funkcja_pakietu2()
funkcja_pakietu_zagn()

from pakiet import *  # przyjda tylko nazwy wypisane w __all__
funkcja_pakietu1()

# 7 Krok modul spoza folderu aplikacji

# pakiety/
# ├── modul_zew.py                   <-- POZA folderem aplikacji
# └── projekt/
#     ├── main.py
#     ├── modul1.py
#     ├── modul2.py
#     └── pakiet/ ...

# import modul_zew # ModuleNotFoundError: No module named 'modul_zew'

import sys
from pathlib import Path

# Python szuka modulow w folderach zapisanych w sys.path
# dopisujemy folder pakiety/ (folder nad projekt/), wtedy modul_zew sie znajdzie
sys.path.append(str(Path(__file__).resolve().parent.parent))

import modul_zew
modul_zew.funkcja_zew()

# Pulapka podczas importowania
# * Cykliczne importy --> ImportError, rozwiazanie: przeprojektowanie zaleznosci albo import lokalny w funkcji (przyklad nizej)
# * Shadowing --> nazwanie pliku jak biblioteki, np. random.py przykryje modul random
# * ModuleNotFoundError --> Python nie znalazl modulu w zadnym folderze z sys.path
# * from modul import * --> unikaj, importuj tylko to, co potrzebujesz

# Przyklad importu cyklicznego i jak go uniknac
# modul1.py i modul2.py importuja sie nawzajem, ale wewnatrz funkcji, a nie na gorze pliku
# dzieki temu nie ma ImportError

from modul1 import wywolaj_modul2
wywolaj_modul2()

from modul2 import wywolaj_modul1
wywolaj_modul1()
