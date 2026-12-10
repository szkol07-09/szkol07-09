print('Laduje modul2')

# modul2 i modul1 importuja sie nawzajem
# gdyby oba importy byly na gorze plikow, dostalibysmy ImportError (circular import)
# from modul1 import funkcja_modul1

def funkcja_modul2():
    print("[modul2] funkcja_modul2 dziala")

def wywolaj_modul1():
    # rozwiazanie: import lokalny wewnatrz funkcji
    # wykona sie dopiero przy wywolaniu, kiedy oba moduly sa juz zaladowane
    # from .modul1 import funkcja_modul1 --> z kropka nie dziala, bo modul2 nie jest w pakiecie
    # (ImportError: attempted relative import with no known parent package)
    from modul1 import funkcja_modul1
    funkcja_modul1()
