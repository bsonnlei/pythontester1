# Implementiere hier deine Lösung.
from abc import ABC, abstractmethod


class Elektronikgeraet(ABC):
    def __init__(self, hersteller, leistung):
        self.hersteller = hersteller
        self.leistung = leistung

    @abstractmethod
    def einschalten(self):
        pass

    @abstractmethod
    def status_bericht(self):
        return (
            f"Das Gerät von {self.hersteller} "
            f"hat eine Leistung von {self.leistung}W"
        )


class Laptop(Elektronikgeraet):
    def __init__(self, hersteller, leistung, name, akku_kapazitaet):
        super().__init__(hersteller, leistung)
        self.name = name
        self.akku_kapazitaet = akku_kapazitaet

    def einschalten(self):
        return f"Das Gerät {self.name} ist nun aktiv"

    def zuklappen(self):
        return f"Das Gerät {self.name} ist nun abgeschaltet"

    def status_bericht(self):
        return (
            super().status_bericht()
            + f" heißt {self.name} und besitzt einen Akku mit {self.akku_kapazitaet}Ah"
        )