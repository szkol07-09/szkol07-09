# pip install click

import click

@click.command()
@click.option("--imie",prompt='Twoje imie', help='Imie uzytkownika')
@click.option("--wiek",type=int,prompt='Twoj wiek',help='Wiek uzytkownika')
@click.option("--krzyk",is_flag=True,help='Wypisz wielkimi literami')
def profil(imie,wiek,krzyk):
    """Wyswietla profil uzytkownika."""
    wiadomosc = f'{imie} ma {wiek} lat'
    if krzyk:
        wiadomosc = wiadomosc.upper()
    click.echo(wiadomosc)

if __name__ == '__main__':
    profil()

# python profil.py
# python profil.py --krzyk
# python profil.py --imie Dominik --wiek 30
# python profil.py --imie Dominik --wiek 30 --krzyk