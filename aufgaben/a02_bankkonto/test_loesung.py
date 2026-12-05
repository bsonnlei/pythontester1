import inspect
import pytest
from . import loesung as m

def test_01():
    assert m.Bankkonto("Max",100).einzahlen(20)==120

def test_02():
    a=m.Bankkonto("Max",100)
    assert a.abheben(30)==70
    assert a.kontostand==70

def test_03():
    a=m.Bankkonto("Max",100)
    with pytest.raises(ValueError): a.abheben(101)
    assert a.kontostand==100

def test_04():
    with pytest.raises(ValueError): m.Bankkonto("Max",-1)

def test_05():
    a=m.Bankkonto("Max",100)
    with pytest.raises(ValueError): a.einzahlen(0)

def test_06():
    assert isinstance(m.Bankkonto.kontostand, property)

