import inspect
from . import loesung as m


def test_abstrakt():
    assert inspect.isabstract(m.Beobachter)
    assert 'aktualisieren' in m.Beobachter.__abstractmethods__


def test_vererbung():
    assert issubclass(m.Empfaenger, m.Beobachter)
    assert issubclass(m.NachrichtenArchiv, m.Beobachter)


def test_einzelbeobachter():
    a = m.Empfaenger()
    assert a.nachricht == ''
    a.aktualisieren('Hallo')
    assert a.nachricht == 'Hallo'


def test_protokoll():
    p = m.NachrichtenArchiv()
    assert p.nachrichten == []
    p.aktualisieren('Hallo')
    p.aktualisieren('Neue Meldung')
    assert p.nachrichten == ['Hallo', 'Neue Meldung']


def test_leer():
    s = m.Nachrichtenkanal()
    assert s.beobachter == []
    assert s.nachricht == ''
    s.veroeffentlichen('Hallo')
    assert s.nachricht == 'Hallo'


def test_anmelden():
    s, a = m.Nachrichtenkanal(), m.Empfaenger()
    s.anmelden(a)
    assert a in s.beobachter
    s.veroeffentlichen('Hallo')
    assert a.nachricht == 'Hallo'


def test_mehrere():
    s, a, p = m.Nachrichtenkanal(), m.Empfaenger(), m.NachrichtenArchiv()
    s.anmelden(a)
    s.anmelden(p)
    s.veroeffentlichen('Hallo')
    s.veroeffentlichen('Neue Meldung')
    assert a.nachricht == 'Neue Meldung'
    assert p.nachrichten == ['Hallo', 'Neue Meldung']


def test_abmelden():
    s, a, p = m.Nachrichtenkanal(), m.Empfaenger(), m.NachrichtenArchiv()
    s.anmelden(a)
    s.anmelden(p)
    s.veroeffentlichen('Hallo')
    s.abmelden(a)
    s.veroeffentlichen('Neue Meldung')
    assert a not in s.beobachter
    assert a.nachricht == 'Hallo'
    assert p.nachrichten == ['Hallo', 'Neue Meldung']


def test_eigene_listen():
    s, t = m.Nachrichtenkanal(), m.Nachrichtenkanal()
    p, q = m.NachrichtenArchiv(), m.NachrichtenArchiv()
    s.anmelden(p)
    s.veroeffentlichen('Hallo')
    assert t.beobachter == []
    assert q.nachrichten == []


def test_delegation():
    class Probe(m.Beobachter):
        def __init__(self):
            self.werte = []
        def aktualisieren(self, wert):
            self.werte.append(wert)
    s, p = m.Nachrichtenkanal(), Probe()
    s.anmelden(p)
    assert p.werte == []
    s.veroeffentlichen('Hallo')
    s.benachrichtigen()
    s.veroeffentlichen('Hallo')
    assert p.werte == ['Hallo', 'Hallo', 'Hallo']
    s.abmelden(p)
    assert p.werte == ['Hallo', 'Hallo', 'Hallo']
