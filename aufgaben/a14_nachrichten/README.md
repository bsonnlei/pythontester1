# A14 – Nachrichtenkanal mit Abonnenten

Implementiere alle Klassen in einer einzigen Python-Datei. (10 Punkte)

- `Beobachter` ist eine abstrakte Basisklasse mit der abstrakten Methode `aktualisieren(self, nachricht: str) -> None`.
- `Empfaenger` erbt von `Beobachter`. Der parameterlose Konstruktor initialisiert `nachricht` mit `''`. `aktualisieren()` speichert den erhaltenen Wert in diesem Attribut.
- `NachrichtenArchiv` erbt ebenfalls von `Beobachter`. Der parameterlose Konstruktor erzeugt eine eigene leere Liste `nachrichten`. `aktualisieren()` hängt den erhaltenen Wert an diese Liste an.
- `Nachrichtenkanal` besitzt einen parameterlosen Konstruktor, eine eigene leere Liste `beobachter` und das Attribut `nachricht` mit dem Anfangswert `''`.
- `anmelden(beobachter)` fügt einen Beobachter hinzu. `abmelden(beobachter)` entfernt einen vorhandenen Beobachter. Beide Methoden lösen keine Benachrichtigung aus.
- `benachrichtigen()` ruft für jeden angemeldeten Beobachter `aktualisieren()` mit dem aktuellen Wert auf.
- `veroeffentlichen(self, nachricht: str) -> None` speichert den neuen Wert und ruft `benachrichtigen()` auf, auch wenn der Wert unverändert ist.
- Verwende bei der Benachrichtigung keine Typunterscheidung zwischen den konkreten Beobachtern.

Schreibe keine eigene Ein- oder Ausgabe und rufe keine Testfunktion auf. Ungültige Eingaben, doppelte Anmeldungen und das Abmelden nicht angemeldeter Beobachter werden nicht geprüft.

## Beispiel

```python
s = Nachrichtenkanal()
a = Empfaenger()
p = NachrichtenArchiv()
s.anmelden(a)
s.anmelden(p)
s.veroeffentlichen('Hallo')
print(a.nachricht)  # Hallo
s.abmelden(a)
s.veroeffentlichen('Neue Meldung')
print(a.nachricht)  # Hallo
print(p.nachrichten)  # ['Hallo', 'Neue Meldung']
```

## Lokale Tests

```bash
python -m pytest aufgaben/a14_nachrichten -v
```

Musterlösung: `musterloesungen/a14_nachrichten.py`.
