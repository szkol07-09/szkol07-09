# 10.3.1: Napisz program pizza.py z opcją --rozmiar
# (tylko S, M lub L, wymagana) i flagą --na-wynos.
# Ma wypisać np. Pizza L, na wynos albo Pizza M,
# na miejscu.

import click

@click.command()
@click.option("--rozmiar",type=click.Choice(['S','M','L']),required=True,help='Rozmiar pizzy')
@click.option("--na-wynos",is_flag=True)  # click zamieni na-wynos na parametr na_wynos
def pizza(rozmiar, na_wynos):
    gdzie = "na wynos" if na_wynos else 'na miejscu'
    click.echo(f'Pizza {rozmiar}, {gdzie}')

if __name__ == '__main__':
    pizza()

# python pizza.py
# python pizza.py --rozmiar S
# python pizza.py --rozmiar M --na-wynos