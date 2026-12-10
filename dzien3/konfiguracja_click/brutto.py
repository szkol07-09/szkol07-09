# 10.1.1: Napisz program brutto.py, który przyjmuje cenę netto jako argument
# (click.argument, liczba zmiennoprzecinkowa) oraz opcję --vat
# (liczba całkowita, domyślnie 23) i wypisuje cenę brutto. python brutto.py 100
# --> Brutto: 123.0 zł, python brutto.py 100 --vat 8 --> Brutto: 108.0 zł.

import click

@click.command()
@click.option("--vat",type=int,default=23, help='stawka vat w %')
@click.argument('liczba',type=float)  # liczba to cena netto, w --help widac LICZBA (nazwa netto bylaby czytelniejsza)
def brutto(vat,liczba):
    wynik = liczba + (liczba * vat / 100)
    # mozna dodac round(wynik, 2), bo np. dla 19.99 wychodzi 24.587699999999998 zamiast 24.59
    click.echo(f"Brutto: {wynik} zl")

if __name__ == '__main__':
    brutto()

# python brutto.py 100
# python brutto.py 100 --vat 8
# python brutto.py