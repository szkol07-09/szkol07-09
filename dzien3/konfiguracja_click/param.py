# pip install click

import click

# to samo co profil.py, ale opcje podane w params= zamiast dekoratorow
# params= w @click.command dziala dopiero od click 8.1 (na 8.0.4 bedzie TypeError)
@click.command(params=[
    click.Option(["--imie"], prompt='Twoje imie', help='Imie uzytkownika'),
    click.Option(["--wiek"], type=int, prompt='Twoj wiek', help='Wiek uzytkownika'),
    click.Option(["--krzyk"], is_flag=True, help='Wypisz wielkimi literami'),
])
def profil(imie,wiek,krzyk):
    """Wyswietla profil uzytkownika."""
    wiadomosc = f'{imie} ma {wiek} lat'
    if krzyk:
        wiadomosc = wiadomosc.upper()
    click.echo(wiadomosc)

if __name__ == '__main__':
    profil()

# python param.py
# python param.py --krzyk
# python param.py --imie Dominik --wiek 30
# python param.py --imie Dominik --wiek 30 --krzyk