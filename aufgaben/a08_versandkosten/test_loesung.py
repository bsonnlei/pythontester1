import inspect
import pytest
from . import loesung as m


def test_abstrakte_klasse():
    assert inspect.isabstract(m.Versandart)
    with pytest.raises(TypeError):
        m.Versandart()


def test_standardversand():
    assert issubclass(m.Standardversand, m.Versandart)
    assert m.Standardversand().berechne(4, 20) == pytest.approx(6)
    assert m.Standardversand().berechne(2.5, 15) == pytest.approx(4.75)


def test_expressversand():
    assert issubclass(m.Expressversand, m.Versandart)
    assert m.Expressversand().berechne(4, 20) == pytest.approx(15)
    assert m.Expressversand().berechne(2.5, 15) == pytest.approx(11.75)


def test_standardwerte():
    assert m.Versandkostenrechner().berechne() == pytest.approx(6)
    assert m.Versandkostenrechner(8).berechne() == pytest.approx(8)


@pytest.mark.parametrize('strategie', [None, 'ungueltig', 42, object()])
def test_standardstrategie(strategie):
    assert m.Versandkostenrechner(6, 30, strategie).berechne() == pytest.approx(8)


def test_strategiewechsel():
    r = m.Versandkostenrechner(4, 20, m.Standardversand())
    r.setze_versandart(m.Expressversand())
    assert r.berechne() == pytest.approx(15)
    r.setze_versandart(m.Standardversand())
    assert r.berechne() == pytest.approx(6)


def test_delegation():
    class Sonderversand(m.Versandart):
        def berechne(self, gewicht, entfernung):
            return gewicht + entfernung
    r = m.Versandkostenrechner(4, 20, Sonderversand())
    assert r.berechne() == 24
    r.gewicht = 6
    r.entfernung = 30
    assert r.berechne() == 36
