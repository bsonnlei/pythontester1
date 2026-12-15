from abc import ABC, abstractmethod


class Mitarbeiter(ABC):
    def __init__(self, name, gehalt):
        self.name = name
        self.gehalt = gehalt

    @abstractmethod
    def arbeiten(self):
        pass

    @abstractmethod
    def beschreibung(self):
        return f"Der Mitarbeiter mit dem Namen {self.name} hat ein Gehalt von {self.gehalt} Euro"


class Manager(Mitarbeiter):
    def __init__(self, name, gehalt, anzahl_mitarbeiter):
        super().__init__(name, gehalt)
        self.anzahl_mitarbeiter = anzahl_mitarbeiter

    def beschreibung(self):
        return super().beschreibung() + f" und leitet {self.anzahl_mitarbeiter} Mitarbeiter"

    def arbeiten(self):
        return f"{self.name} leitet das Team"

    def besprechung(self):
        return "Besprechung beginnt"
