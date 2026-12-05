import inspect
import pytest
from . import loesung as m

def test_01():
    assert inspect.isabstract(m.Mitarbeiter)

def test_02():
    assert {"gehalt","bericht"} <= m.Mitarbeiter.__abstractmethods__

def test_03():
    assert issubclass(m.Angestellter,m.Mitarbeiter) and issubclass(m.Stundenkraft,m.Mitarbeiter)

def test_04():
    assert m.Angestellter("Eva",2000).bericht()=="Mitarbeiter: Eva, Gehalt: 2000 EUR"

def test_05():
    assert m.Stundenkraft("Max",20,15).gehalt()==300

def test_06():
    assert m.Stundenkraft("Max",20,15).bericht()=="Mitarbeiter: Max, Gehalt: 300 EUR"

