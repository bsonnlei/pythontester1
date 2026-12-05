import inspect
import pytest
from . import loesung as m

def test_01():
    assert issubclass(m.Elektroauto,m.Fahrzeug)

def test_02():
    assert m.Fahrzeug("VW",150).beschreibung()=="VW mit 150kW"

def test_03():
    assert m.Elektroauto("VW",150,77).beschreibung()=="VW mit 150kW und 77kWh Akku"

def test_04():
    assert m.Elektroauto("Kia",100,50).beschreibung()=="Kia mit 100kW und 50kWh Akku"

def test_05():
    assert m.Elektroauto("VW",150,77).laden()=="Akku wird geladen"

