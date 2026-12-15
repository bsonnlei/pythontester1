from abc import ABC, abstractmethod


class Fahrzeug(ABC):
    def __init__(self, marke, geschwindigkeit):
        self.marke = marke
        self.geschwindigkeit = geschwindigkeit

    @abstractmethod
    def bewegen(self):
        pass

    @abstractmethod
    def beschreibung(self):
        return f"Das Fahrzeug mit der Marke {self.marke} hat eine Geschwindigkeit von {self.geschwindigkeit}km/h"


class Auto(Fahrzeug):
    def __init__(self, marke, geschwindigkeit, anzahl_tueren):
        super().__init__(marke, geschwindigkeit)
        self.anzahl_tueren = anzahl_tueren

    def beschreibung(self):
        return super().beschreibung() + f" und besitzt {self.anzahl_tueren} Türen"

    def bewegen(self):
        return f"{self.marke} fährt gerade"

    def hupen(self):
        return "Tüt Tüt"
