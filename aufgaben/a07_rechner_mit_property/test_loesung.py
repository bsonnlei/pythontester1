import inspect
import pytest
from . import loesung as m


def test_abstrakte_klasse():
    assert inspect.isabstract(m.Rechenart)
    with pytest.raises(TypeError):
        m.Rechenart()


def test_addition():
    assert issubclass(m.Addition, m.Rechenart)
    assert m.Addition().berechne(8, 4) == 12
    assert m.Addition().berechne(-2, 0.5) == -1.5


def test_multiplikation():
    assert issubclass(m.Multiplikation, m.Rechenart)
    assert m.Multiplikation().berechne(8, 4) == 32
    assert m.Multiplikation().berechne(-2, 0.5) == -1


def test_standardwerte():
    assert m.Rechner().berechne() == 12
    assert m.Rechner(5).berechne() == 9


@pytest.mark.parametrize("strategie", [None, "ungueltig", 42, object()])
def test_standardstrategie(strategie):
    assert m.Rechner(5, 3, strategie).berechne() == 8


def test_strategiewechsel():
    r = m.Rechner(8, 4, m.Addition())
    r.setze_rechenart(m.Multiplikation())
    assert r.berechne() == 32
    r.setze_rechenart(m.Addition())
    assert r.berechne() == 12


def test_delegation():
    class Subtraktion(m.Rechenart):
        def berechne(self, a, b):
            return a - b
    r = m.Rechner(8, 4, Subtraktion())
    assert r.berechne() == 4
    r.a = 10
    r.b = 3
    assert r.berechne() == 7


@pytest.mark.parametrize("name", ["a", "b"])
def test_property(name):
    prop = getattr(m.Rechner, name)
    assert isinstance(prop, property)
    assert prop.fget is not None and prop.fset is not None
    assert inspect.signature(prop.fget).return_annotation == float
    parameter = list(inspect.signature(prop.fset).parameters.values())[1]
    assert parameter.annotation == float
    r = m.Rechner()
    setattr(r, name, 2.5)
    assert getattr(r, name) == 2.5
