# pip install click

import click

@click.command()
@click.option("--rozmiar",type=click.Choice(["S","M","L"]),default="M")
def koszulka(rozmiar):
    click.echo(f'Rozmiar: {rozmiar}')

if __name__ == '__main__':
    koszulka()

# python wybory.py
# python wybory.py --rozmiar S
# python wybory.py --rozmiar XL