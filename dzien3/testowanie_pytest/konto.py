class Konto:
    def __init__(self,saldo):
        self.saldo = saldo
    def wplac(self,kwota):
        self.saldo += kwota