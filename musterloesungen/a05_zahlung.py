from abc import ABC, abstractmethod
class Zahlungsmethode(ABC):
    @abstractmethod
    def bezahlen(self,betrag): pass
class Barzahlung(Zahlungsmethode):
    def bezahlen(self,betrag): return f"Bar: {betrag} EUR"
class Kartenzahlung(Zahlungsmethode):
    def bezahlen(self,betrag): return f"Karte: {betrag} EUR"
def kassieren(methode,betrag): return methode.bezahlen(betrag)
