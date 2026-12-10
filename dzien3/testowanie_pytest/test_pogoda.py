from unittest.mock import patch
from pogoda import aktualna_temperatura
import requests

# mock to atrapa, ktora w tescie zastepuje prawdziwy obiekt

def test_temperatura():
    # podmieniamy requests.get na atrape, bez prawdziwego zapytania
    with patch("pogoda.requests.get") as mock_get:
        mock_get.return_value.json.return_value = {"temp": 20}
        wynik = aktualna_temperatura("Warszawa")
        assert wynik == 20
        mock_get.assert_called_once()

# side_effect: atrapa, ktora zamiast zwracac wartosc rzuca wyjatek
def test_timeout():
    with patch("pogoda.requests.get", side_effect=requests.Timeout):
        assert aktualna_temperatura("Warszawa") is None