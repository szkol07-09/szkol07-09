import requests

# wersja bez timeoutu, przy zawieszonym API czeka w nieskonczonosc
def temperatura_bez_timeoutu(miasto):
    odp = requests.get(f"https://api.pogoda.pl/{miasto}")  # prawdziwe zapytanie do API (adres przykladowy)
    return odp.json()["temp"]

# wersja z timeoutem, przy przekroczeniu czasu zwraca None
def aktualna_temperatura(miasto):
    try:
        odp = requests.get(f"https://api.pogoda.pl/{miasto}", timeout=5)
    except requests.Timeout:
        return None
    return odp.json()["temp"]