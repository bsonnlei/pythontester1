import inspect
import pytest
from . import loesung as m


def test_abstrakt():
    assert inspect.isabstract(m.DateisystemElement)
    assert 'groesse' in m.DateisystemElement.__abstractmethods__


def test_vererbung():
    assert issubclass(m.Datei, m.DateisystemElement)
    assert issubclass(m.Ordner, m.DateisystemElement)


@pytest.mark.parametrize('wert', [10, 2.5])
def test_einzelelement(wert):
    a = m.Datei('A', wert)
    assert a.name == 'A'
    assert a.groesse() == wert


def test_leer():
    assert m.Ordner('G').groesse() == 0


def test_hinzufuegen():
    g = m.Ordner('G')
    g.hinzufuegen(m.Datei('A', 10))
    g.hinzufuegen(m.Datei('B', 20))
    assert g.groesse() == 30


def test_entfernen():
    g = m.Ordner('G')
    a = m.Datei('A', 10)
    g.hinzufuegen(a)
    g.entfernen(a)
    assert g.groesse() == 0


def test_verschachtelung():
    a, b, c = [m.Ordner(n) for n in 'ABC']
    a.hinzufuegen(b)
    b.hinzufuegen(c)
    c.hinzufuegen(m.Datei('X', 15))
    a.hinzufuegen(m.Datei('Y', 5))
    assert a.groesse() == 20
    c.hinzufuegen(m.Datei('Z', 2))
    assert a.groesse() == 22


def test_eigene_liste():
    a, b = m.Ordner('A'), m.Ordner('B')
    a.hinzufuegen(m.Datei('X', 5))
    assert b.groesse() == 0


def test_delegation():
    class Probe(m.DateisystemElement):
        def groesse(self):
            return 7
    g = m.Ordner('G')
    g.hinzufuegen(Probe())
    assert g.groesse() == 7
