# A13 – Wetterstation mit Temperaturbeobachtern

Implementiere alle Klassen in einer einzigen Python-Datei. (10 Punkte)

- `Beobachter` ist eine abstrakte Basisklasse mit der abstrakten Methode `aktualisieren(self, temperatur: float) -> None`.
- `Anzeige` erbt von `Beobachter`. Der parameterlose Konstruktor initialisiert `temperatur` mit `0.0`. `aktualisieren()` speichert den erhaltenen Wert in diesem Attribut.
- `TemperaturProtokoll` erbt ebenfalls von `Beobachter`. Der parameterlose Konstruktor erzeugt eine eigene leere Liste `temperaturen`. `aktualisieren()` hängt den erhaltenen Wert an diese Liste an.
- `Wetterstation` besitzt einen parameterlosen Konstruktor, eine eigene leere Liste `beobachter` und das Attribut `temperatur` mit dem Anfangswert `0.0`.
- `anmelden(beobachter)` fügt einen Beobachter hinzu. `abmelden(beobachter)` entfernt einen vorhandenen Beobachter. Beide Methoden lösen keine Benachrichtigung aus.
- `benachrichtigen()` ruft für jeden angemeldeten Beobachter `aktualisieren()` mit dem aktuellen Wert auf.
- `setze_temperatur(self, temperatur: float) -> None` speichert den neuen Wert und ruft `benachrichtigen()` auf, auch wenn der Wert unverändert ist.
- Verwende bei der Benachrichtigung keine Typunterscheidung zwischen den konkreten Beobachtern.

Schreibe keine eigene Ein- oder Ausgabe und rufe keine Testfunktion auf. Ungültige Eingaben, doppelte Anmeldungen und das Abmelden nicht angemeldeter Beobachter werden nicht geprüft.

## Beispiel

```python
s = Wetterstation()
a = Anzeige()
p = TemperaturProtokoll()
s.anmelden(a)
s.anmelden(p)
s.setze_temperatur(21.5)
print(a.temperatur)  # 21.5
s.abmelden(a)
s.setze_temperatur(23.0)
print(a.temperatur)  # 21.5
print(p.temperaturen)  # [21.5, 23.0]
```

## Lokale Tests

```bash
python -m pytest aufgaben/a13_wetterstation -v
```

Musterlösung: `musterloesungen/a13_wetterstation.py`.
