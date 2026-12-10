# tego pliku nie uruchamiasz, to sama instrukcja
# komendy wpisujesz w terminalu (cmd, PowerShell albo terminal w Linuxie),
# nie w konsoli Pythona po >>>

# KROK 1
# przejdz na katalog z projektem w wierszu polecen

# windows
# cd C:\Users\....
# linux
# cd /home/labuser/Pulpit/szkolenie/dzien3/konfiguracja_click/srodowisko_wirtualne/

# KROK 2
# zapisac wersje pythona
# python --version
# zapisz wersje w pliku tekstowym
# python --version > README.txt

# KROK 3
# linux/windows
# python -m venv venv

# KROK 4
# wejscie na wirtualne srodowisko
# windows
# venv\Scripts\activate
# linux
# source venv/bin/activate

# jesli PowerShell blokuje skrypt (running scripts is disabled on this system):
# Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

# sprawdzenie, czy venv dziala
# w wierszu polecen pojawia sie (venv)
# windows cmd
# where python
# windows PowerShell (samo where to tam co innego)
# where.exe python
# linux
# which python
# sciezka do pythona powinna prowadzic do folderu venv

# deactivate --> wyjscie

# KROK 5
# od tego kroku venv musi byc aktywny, na poczatku linii w terminalu widac (venv)
# instalacja bibliotek

# pip install click --> domyslnie najnowsza wersja
# pip install click==8.0.4 --> instalacja konkretnej wersji

# KROK 6
# sprawdzanie bibliotek
# pip list

# KROK 7
# zapis zaleznosci w pliku
# pip freeze > requirements.txt
# pip freeze zapisuje wszystko, co jest zainstalowane w srodowisku,
# dlatego w requirements.txt sa tez np. pytest i requests, a nie tylko click

# czego nie wrzucac na repo
# folder venv dopisz do pliku .gitignore
# na repo trafia tylko requirements.txt, z niego kazdy odtworzy srodowisko

# KROK 8 (np. za rok)
# stawiamy nowe srodowisko: wykonaj KROK 3 i KROK 4
# potem instalacja bibliotek z requirements.txt w aktywnym venv
# pip install -r requirements.txt

# KROK 9
# usuwanie bibliotek
# pip uninstall click --> usuwa z pytaniem
# pip uninstall click -y --> usuwa bez pytania
# pip uninstall -r requirements.txt -y --> usuwa wszystkie biblioteki z pliku txt
