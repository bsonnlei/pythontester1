class Fahrzeug:
    def __init__(self, hersteller, leistung):
        self.hersteller=hersteller
        self.leistung=leistung
    def beschreibung(self):
        return f"{self.hersteller} mit {self.leistung}kW"
class Elektroauto(Fahrzeug):
    def __init__(self, hersteller, leistung, akku):
        super().__init__(hersteller, leistung)
        self.akku=akku
    def beschreibung(self):
        return f"{super().beschreibung()} und {self.akku}kWh Akku"
    def laden(self):
        return "Akku wird geladen"
