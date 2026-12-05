import inspect
import pytest
from . import loesung as m

def test_01():
    assert inspect.isabstract(m.Elektronikgeraet)

def test_02():
    assert {"einschalten", "status_bericht"} <= m.Elektronikgeraet.__abstractmethods__

def test_03():
    assert issubclass(m.Laptop, m.Elektronikgeraet)

def test_04():
    assert m.Laptop("Lenovo",5000,"R1",50).einschalten() == "Das Gerät R1 ist nun aktiv"

def test_05():
    assert m.Laptop("Lenovo",5000,"R1",50).zuklappen() == "Das Gerät R1 ist nun abgeschaltet"

def test_06():
    assert m.Laptop("Lenovo",5100,"X1",35).status_bericht() == "Das Gerät von Lenovo hat eine Leistung von 5100W heißt X1 und besitzt einen Akku mit 35Ah"

def test_07():
    assert m.Laptop("Dell",65,"X2",40).status_bericht() == "Das Gerät von Dell hat eine Leistung von 65W heißt X2 und besitzt einen Akku mit 40Ah"

