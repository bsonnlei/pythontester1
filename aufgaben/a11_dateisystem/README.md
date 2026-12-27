# A11 – Ordner und Datei

Implementiere alle Klassen in einer einzigen Python-Datei. (10 Punkte)

- `DateisystemElement` ist eine abstrakte Basisklasse mit der abstrakten Methode `groesse(self) -> float`.
- `Datei` erbt von `DateisystemElement`. Der Konstruktor erhält `name: str` und `dateigroesse: float`. Beide Werte werden gespeichert. `groesse()` liefert den gespeicherten Wert in Byte.
- `Ordner` erbt ebenfalls von `DateisystemElement`. Der Konstruktor erhält `name: str`. Jedes Objekt besitzt eine eigene, anfangs leere Liste `elemente`.
- `hinzufuegen(element)` fügt ein Element hinzu, `entfernen(element)` entfernt ein vorhandenes Element.
- `groesse()` liefert die Summe der Werte aller enthaltenen Elemente. Ein leerer Ordner liefert 0. Auch weitere Objekte vom Typ `Ordner` können enthalten sein, beliebig tief verschachtelt.
- Verwende keine Typunterscheidung zwischen den konkreten Unterklassen bei der Berechnung. Rufe deren gemeinsame Methode auf.

Schreibe keine eigene Ein- oder Ausgabe und rufe keine Testfunktion auf. Ungültige Eingaben, zyklische Strukturen und das Entfernen nicht vorhandener Elemente werden nicht geprüft.

## Beispiel

```python
a = Datei("A", 10)
b = Datei("B", 20)
innen = Ordner("Innen")
innen.hinzufuegen(b)
aussen = Ordner("Aussen")
aussen.hinzufuegen(a)
aussen.hinzufuegen(innen)
print(aussen.groesse())  # 30
aussen.entfernen(a)
print(aussen.groesse())  # 20
```

## Lokale Tests

```bash
python -m pytest aufgaben/a11_dateisystem -v
```

Musterlösung: `musterloesungen/a11_dateisystem.py`.
