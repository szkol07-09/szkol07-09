# pip install click

import click

@click.command()
@click.option("--imie",default="swiecie", help='Kogo przywitac')
def przywitaj(imie):
    click.echo(f'Czesc, {imie}!')

if __name__ == '__main__':
    przywitaj()

# python program.py
# python program.py --imie Ala