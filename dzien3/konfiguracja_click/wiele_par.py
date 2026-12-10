# pip install click

import click

@click.command()
@click.option("--liczba",type=int, default=1, help="ile razy powtorzyc tekst")
@click.argument('tekst') # argument pozycyjny
def powtorz(liczba, tekst):
    for _ in range(liczba):
        click.echo(tekst)

if __name__ == '__main__':
    powtorz()

# python wiele_par.py "hej"
# python wiele_par.py "hej" --liczba 4
