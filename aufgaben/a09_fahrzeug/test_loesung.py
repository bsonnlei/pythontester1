import inspect
import pytest
from . import loesung as m


def test_abstrakte_klasse():
    assert inspect.isabstract(m.Fahrzeug)
    with pytest.raises(TypeError):
        m.Fahrzeug('VW', 50)


def test_abstrakte_methoden():
    assert {'bewegen', 'beschreibung'} <= m.Fahrzeug.__abstractmethods__


def test_vererbung():
    assert issubclass(m.Auto, m.Fahrzeug)
    assert not inspect.isabstract(m.Auto)


@pytest.mark.parametrize('name,wert,anzahl', [('VW', 50, 4), ('Test', 100, 2)])
def test_attribute(name, wert, anzahl):
    a = m.Auto(name, wert, anzahl)
    assert (a.marke, a.geschwindigkeit, a.anzahl_tueren) == (name, wert, anzahl)


def test_default_implementierung():
    class Probe(m.Fahrzeug):
        def bewegen(self):
            pass
        def beschreibung(self):
            return super().beschreibung()
    assert Probe('VW', 50).beschreibung() == 'Das Fahrzeug mit der Marke VW hat eine Geschwindigkeit von 50km/h'


def test_beschreibung():
    a = m.Auto('VW', 50, 4)
    assert a.beschreibung() == 'Das Fahrzeug mit der Marke VW hat eine Geschwindigkeit von 50km/h und besitzt 4 Türen'


def test_beschreibung_andere_werte():
    a = m.Auto('Test', 100, 2)
    assert a.beschreibung() == f"Das Fahrzeug mit der Marke {a.marke} hat eine Geschwindigkeit von {a.geschwindigkeit}km/h und besitzt {a.anzahl_tueren} Türen"


def test_bewegen():
    assert m.Auto('VW', 50, 4).bewegen() == 'VW fährt gerade'
    a = m.Auto('Test', 100, 2)
    assert a.bewegen() == f"{a.marke} fährt gerade"


def test_hupen():
    assert m.Auto('VW', 50, 4).hupen() == 'Tüt Tüt'
