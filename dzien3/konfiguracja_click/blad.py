# pip install click

import click

# click zamienia nazwe opcji --max-wiek na parametr max_wiek (bez --, myslnik na podkreslnik),
# wiec parametr funkcji musi nazywac sie max_wiek, inaczej program wywali sie przy starcie
@click.command()
@click.option("--max-wiek",type=int,default=99)
def koszulka(wiek):
    pass

if __name__ == '__main__':
    koszulka()

# python blad.py