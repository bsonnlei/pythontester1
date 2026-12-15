# Implementiere hier deine Lösung.
class Bankkonto:
    def __init__(self, inhaber,kontostand):
        if kontostand < 0:
            raise ValueError("kontostand is negative")
        self.inhaber = inhaber
        self.__kontostand = kontostand

    @property
    def kontostand(self):
        return self.__kontostand

    def einzahlen(self, betrag):
        if betrag<= 0:
            raise ValueError("betrag is negative")
        a = self.kontostand + betrag
        self.__kontostand = a
        return a

    def abheben(self,betrag):
        if self.kontostand - betrag < 0:
            raise ValueError("kontostand is negative")
        a = self.kontostand - betrag;
        self.__kontostand = a;
        return a;
