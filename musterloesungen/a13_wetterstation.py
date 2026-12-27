from abc import ABC, abstractmethod


class Beobachter(ABC):
    @abstractmethod
    def aktualisieren(self, temperatur: float) -> None:
        pass


class Anzeige(Beobachter):
    def __init__(self):
        self.temperatur = 0.0

    def aktualisieren(self, temperatur: float) -> None:
        self.temperatur = temperatur


class TemperaturProtokoll(Beobachter):
    def __init__(self):
        self.temperaturen = []

    def aktualisieren(self, temperatur: float) -> None:
        self.temperaturen.append(temperatur)


class Wetterstation:
    def __init__(self):
        self.beobachter = []
        self.temperatur = 0.0

    def anmelden(self, beobachter: Beobachter) -> None:
        self.beobachter.append(beobachter)

    def abmelden(self, beobachter: Beobachter) -> None:
        self.beobachter.remove(beobachter)

    def benachrichtigen(self) -> None:
        for beobachter in self.beobachter:
            beobachter.aktualisieren(self.temperatur)

    def setze_temperatur(self, temperatur: float) -> None:
        self.temperatur = temperatur
        self.benachrichtigen()
