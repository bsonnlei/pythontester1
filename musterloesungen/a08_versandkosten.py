from abc import ABC, abstractmethod


class Versandart(ABC):
    @abstractmethod
    def berechne(self, gewicht: float, entfernung: float) -> float:
        pass


class Standardversand(Versandart):
    def berechne(self, gewicht: float, entfernung: float) -> float:
        return 2 + gewicht * 0.5 + entfernung * 0.1


class Expressversand(Versandart):
    def berechne(self, gewicht: float, entfernung: float) -> float:
        return 5 + gewicht * 1.5 + entfernung * 0.2


class Versandkostenrechner:
    def __init__(self, gewicht: float = 4, entfernung: float = 20, versandart=None) -> None:
        self.gewicht = gewicht
        self.entfernung = entfernung
        if isinstance(versandart, Versandart):
            self.versandart = versandart
        else:
            self.versandart = Standardversand()

    def setze_versandart(self, versandart):
        self.versandart = versandart

    def berechne(self) -> float:
        return self.versandart.berechne(self.gewicht, self.entfernung)
