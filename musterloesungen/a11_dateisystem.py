from abc import ABC, abstractmethod


class DateisystemElement(ABC):
    @abstractmethod
    def groesse(self) -> float:
        pass


class Datei(DateisystemElement):
    def __init__(self, name: str, dateigroesse: float):
        self.name = name
        self.dateigroesse = dateigroesse

    def groesse(self) -> float:
        return self.dateigroesse


class Ordner(DateisystemElement):
    def __init__(self, name: str):
        self.name = name
        self.elemente = []

    def hinzufuegen(self, element: DateisystemElement) -> None:
        self.elemente.append(element)

    def entfernen(self, element: DateisystemElement) -> None:
        self.elemente.remove(element)

    def groesse(self) -> float:
        return sum(element.groesse() for element in self.elemente)
