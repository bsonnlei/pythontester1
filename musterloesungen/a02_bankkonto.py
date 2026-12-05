class Bankkonto:
    def __init__(self, inhaber, kontostand):
        if kontostand < 0: raise ValueError()
        self.inhaber = inhaber
        self.__kontostand = kontostand
    @property
    def kontostand(self):
        return self.__kontostand
    def einzahlen(self, betrag):
        if betrag <= 0: raise ValueError()
        self.__kontostand += betrag
        return self.kontostand
    def abheben(self, betrag):
        if betrag <= 0 or betrag > self.kontostand: raise ValueError()
        self.__kontostand -= betrag
        return self.kontostand
