from abc import ABC, abstractmethod


class BestellElement(ABC):
    @abstractmethod
    def preis(self) -> float:
        pass


class Produkt(BestellElement):
    def __init__(self, name: str, einzelpreis: float):
        self.name = name
        self.einzelpreis = einzelpreis

    def preis(self) -> float:
        return self.einzelpreis


class Paket(BestellElement):
    def __init__(self, name: str):
        self.name = name
        self.elemente = []

    def hinzufuegen(self, element: BestellElement) -> None:
        self.elemente.append(element)

    def entfernen(self, element: BestellElement) -> None:
        self.elemente.remove(element)

    def preis(self) -> float:
        return sum(element.preis() for element in self.elemente)
