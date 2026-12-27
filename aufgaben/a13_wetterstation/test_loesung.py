import inspect
from . import loesung as m


def test_abstrakt():
    assert inspect.isabstract(m.Beobachter)
    assert 'aktualisieren' in m.Beobachter.__abstractmethods__


def test_vererbung():
    assert issubclass(m.Anzeige, m.Beobachter)
    assert issubclass(m.TemperaturProtokoll, m.Beobachter)


def test_einzelbeobachter():
    a = m.Anzeige()
    assert a.temperatur == 0.0
    a.aktualisieren(21.5)
    assert a.temperatur == 21.5


def test_protokoll():
    p = m.TemperaturProtokoll()
    assert p.temperaturen == []
    p.aktualisieren(21.5)
    p.aktualisieren(23.0)
    assert p.temperaturen == [21.5, 23.0]


def test_leer():
    s = m.Wetterstation()
    assert s.beobachter == []
    assert s.temperatur == 0.0
    s.setze_temperatur(21.5)
    assert s.temperatur == 21.5


def test_anmelden():
    s, a = m.Wetterstation(), m.Anzeige()
    s.anmelden(a)
    assert a in s.beobachter
    s.setze_temperatur(21.5)
    assert a.temperatur == 21.5


def test_mehrere():
    s, a, p = m.Wetterstation(), m.Anzeige(), m.TemperaturProtokoll()
    s.anmelden(a)
    s.anmelden(p)
    s.setze_temperatur(21.5)
    s.setze_temperatur(23.0)
    assert a.temperatur == 23.0
    assert p.temperaturen == [21.5, 23.0]


def test_abmelden():
    s, a, p = m.Wetterstation(), m.Anzeige(), m.TemperaturProtokoll()
    s.anmelden(a)
    s.anmelden(p)
    s.setze_temperatur(21.5)
    s.abmelden(a)
    s.setze_temperatur(23.0)
    assert a not in s.beobachter
    assert a.temperatur == 21.5
    assert p.temperaturen == [21.5, 23.0]


def test_eigene_listen():
    s, t = m.Wetterstation(), m.Wetterstation()
    p, q = m.TemperaturProtokoll(), m.TemperaturProtokoll()
    s.anmelden(p)
    s.setze_temperatur(21.5)
    assert t.beobachter == []
    assert q.temperaturen == []


def test_delegation():
    class Probe(m.Beobachter):
        def __init__(self):
            self.werte = []
        def aktualisieren(self, wert):
            self.werte.append(wert)
    s, p = m.Wetterstation(), Probe()
    s.anmelden(p)
    assert p.werte == []
    s.setze_temperatur(21.5)
    s.benachrichtigen()
    s.setze_temperatur(21.5)
    assert p.werte == [21.5, 21.5, 21.5]
    s.abmelden(p)
    assert p.werte == [21.5, 21.5, 21.5]
