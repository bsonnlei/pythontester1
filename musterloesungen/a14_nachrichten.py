from abc import ABC, abstractmethod


class Beobachter(ABC):
    @abstractmethod
    def aktualisieren(self, nachricht: str) -> None:
        pass


class Empfaenger(Beobachter):
    def __init__(self):
        self.nachricht = ''

    def aktualisieren(self, nachricht: str) -> None:
        self.nachricht = nachricht


class NachrichtenArchiv(Beobachter):
    def __init__(self):
        self.nachrichten = []

    def aktualisieren(self, nachricht: str) -> None:
        self.nachrichten.append(nachricht)


class Nachrichtenkanal:
    def __init__(self):
        self.beobachter = []
        self.nachricht = ''

    def anmelden(self, beobachter: Beobachter) -> None:
        self.beobachter.append(beobachter)

    def abmelden(self, beobachter: Beobachter) -> None:
        self.beobachter.remove(beobachter)

    def benachrichtigen(self) -> None:
        for beobachter in self.beobachter:
            beobachter.aktualisieren(self.nachricht)

    def veroeffentlichen(self, nachricht: str) -> None:
        self.nachricht = nachricht
        self.benachrichtigen()
