import inspect
import pytest
from . import loesung as m

def test_01():
    assert inspect.isabstract(m.Zahlungsmethode)

def test_02():
    assert issubclass(m.Barzahlung,m.Zahlungsmethode) and issubclass(m.Kartenzahlung,m.Zahlungsmethode)

def test_03():
    assert m.kassieren(m.Barzahlung(),20)=="Bar: 20 EUR"

def test_04():
    assert m.kassieren(m.Kartenzahlung(),35)=="Karte: 35 EUR"

def test_05():
    class Testzahlung(m.Zahlungsmethode):
        def bezahlen(self,betrag): return f"Test {betrag}"
    assert m.kassieren(Testzahlung(),7)=="Test 7"

