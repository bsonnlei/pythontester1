import inspect
import pytest
from . import loesung as m


def test_abstrakte_klasse():
    assert inspect.isabstract(m.Mitarbeiter)
    with pytest.raises(TypeError):
        m.Mitarbeiter('Anna', 3500)


def test_abstrakte_methoden():
    assert {'arbeiten', 'beschreibung'} <= m.Mitarbeiter.__abstractmethods__


def test_vererbung():
    assert issubclass(m.Manager, m.Mitarbeiter)
    assert not inspect.isabstract(m.Manager)


@pytest.mark.parametrize('name,wert,anzahl', [('Anna', 3500, 5), ('Test', 100, 2)])
def test_attribute(name, wert, anzahl):
    a = m.Manager(name, wert, anzahl)
    assert (a.name, a.gehalt, a.anzahl_mitarbeiter) == (name, wert, anzahl)


def test_default_implementierung():
    class Probe(m.Mitarbeiter):
        def arbeiten(self):
            pass
        def beschreibung(self):
            return super().beschreibung()
    assert Probe('Anna', 3500).beschreibung() == 'Der Mitarbeiter mit dem Namen Anna hat ein Gehalt von 3500 Euro'


def test_beschreibung():
    a = m.Manager('Anna', 3500, 5)
    assert a.beschreibung() == 'Der Mitarbeiter mit dem Namen Anna hat ein Gehalt von 3500 Euro und leitet 5 Mitarbeiter'


def test_beschreibung_andere_werte():
    a = m.Manager('Test', 100, 2)
    assert a.beschreibung() == f"Der Mitarbeiter mit dem Namen {a.name} hat ein Gehalt von {a.gehalt} Euro und leitet {a.anzahl_mitarbeiter} Mitarbeiter"


def test_arbeiten():
    assert m.Manager('Anna', 3500, 5).arbeiten() == 'Anna leitet das Team'
    a = m.Manager('Test', 100, 2)
    assert a.arbeiten() == f"{a.name} leitet das Team"


def test_besprechung():
    assert m.Manager('Anna', 3500, 5).besprechung() == 'Besprechung beginnt'
