from abc import ABC, abstractmethod
class Mitarbeiter(ABC):
    def __init__(self,name): self.name=name
    @abstractmethod
    def gehalt(self): pass
    @abstractmethod
    def bericht(self): return f"Mitarbeiter: {self.name}"
class Angestellter(Mitarbeiter):
    def __init__(self,name,monatsgehalt):
        super().__init__(name)
        self.monatsgehalt=monatsgehalt
    def gehalt(self): return self.monatsgehalt
    def bericht(self): return f"{super().bericht()}, Gehalt: {self.gehalt()} EUR"
class Stundenkraft(Mitarbeiter):
    def __init__(self,name,stunden,stundensatz):
        super().__init__(name)
        self.stunden=stunden
        self.stundensatz=stundensatz
    def gehalt(self): return self.stunden*self.stundensatz
    def bericht(self): return f"{super().bericht()}, Gehalt: {self.gehalt()} EUR"
