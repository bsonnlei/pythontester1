import inspect
import pytest
from . import loesung as m


def test_abstrakt():
    assert inspect.isabstract(m.BestellElement)
    assert 'preis' in m.BestellElement.__abstractmethods__


def test_vererbung():
    assert issubclass(m.Produkt, m.BestellElement)
    assert issubclass(m.Paket, m.BestellElement)


@pytest.mark.parametrize('wert', [10, 2.5])
def test_einzelelement(wert):
    a = m.Produkt('A', wert)
    assert a.name == 'A'
    assert a.preis() == wert


def test_leer():
    assert m.Paket('G').preis() == 0


def test_hinzufuegen():
    g = m.Paket('G')
    g.hinzufuegen(m.Produkt('A', 10))
    g.hinzufuegen(m.Produkt('B', 20))
    assert g.preis() == 30


def test_entfernen():
    g = m.Paket('G')
    a = m.Produkt('A', 10)
    g.hinzufuegen(a)
    g.entfernen(a)
    assert g.preis() == 0


def test_verschachtelung():
    a, b, c = [m.Paket(n) for n in 'ABC']
    a.hinzufuegen(b)
    b.hinzufuegen(c)
    c.hinzufuegen(m.Produkt('X', 15))
    a.hinzufuegen(m.Produkt('Y', 5))
    assert a.preis() == 20
    c.hinzufuegen(m.Produkt('Z', 2))
    assert a.preis() == 22


def test_eigene_liste():
    a, b = m.Paket('A'), m.Paket('B')
    a.hinzufuegen(m.Produkt('X', 5))
    assert b.preis() == 0


def test_delegation():
    class Probe(m.BestellElement):
        def preis(self):
            return 7
    g = m.Paket('G')
    g.hinzufuegen(Probe())
    assert g.preis() == 7
