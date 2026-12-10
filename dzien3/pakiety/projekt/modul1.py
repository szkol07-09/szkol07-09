print('Laduje modul1, __name__ =', __name__)

# modul1 i modul2 importuja sie nawzajem
# gdyby oba importy byly na gorze plikow, dostalibysmy ImportError (circular import)
# from modul2 import funkcja_modul2

def funkcja_modul1():
    print("[modul1] funkcja_modul1 dziala")

def wywolaj_modul2():
    # rozwiazanie: import lokalny wewnatrz funkcji
    # wykona sie dopiero przy wywolaniu, kiedy oba moduly sa juz zaladowane
    # from .modul2 import funkcja_modul2 --> z kropka nie dziala, bo modul1 nie jest w pakiecie
    # (ImportError: attempted relative import with no known parent package)
    from modul2 import funkcja_modul2
    funkcja_modul2()

if __name__=='__main__':
    print('Test modulu:')
    funkcja_modul1()
    wywolaj_modul2()
