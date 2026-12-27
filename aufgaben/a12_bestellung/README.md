# A12 – Paket und Produkt

Implementiere alle Klassen in einer einzigen Python-Datei. (10 Punkte)

- `BestellElement` ist eine abstrakte Basisklasse mit der abstrakten Methode `preis(self) -> float`.
- `Produkt` erbt von `BestellElement`. Der Konstruktor erhält `name: str` und `einzelpreis: float`. Beide Werte werden gespeichert. `preis()` liefert den gespeicherten Wert in Euro.
- `Paket` erbt ebenfalls von `BestellElement`. Der Konstruktor erhält `name: str`. Jedes Objekt besitzt eine eigene, anfangs leere Liste `elemente`.
- `hinzufuegen(element)` fügt ein Element hinzu, `entfernen(element)` entfernt ein vorhandenes Element.
- `preis()` liefert die Summe der Werte aller enthaltenen Elemente. Ein leerer Paket liefert 0. Auch weitere Objekte vom Typ `Paket` können enthalten sein, beliebig tief verschachtelt.
- Verwende keine Typunterscheidung zwischen den konkreten Unterklassen bei der Berechnung. Rufe deren gemeinsame Methode auf.

Schreibe keine eigene Ein- oder Ausgabe und rufe keine Testfunktion auf. Ungültige Eingaben, zyklische Strukturen und das Entfernen nicht vorhandener Elemente werden nicht geprüft.

## Beispiel

```python
a = Produkt("A", 10)
b = Produkt("B", 20)
innen = Paket("Innen")
innen.hinzufuegen(b)
aussen = Paket("Aussen")
aussen.hinzufuegen(a)
aussen.hinzufuegen(innen)
print(aussen.preis())  # 30
aussen.entfernen(a)
print(aussen.preis())  # 20
```

## Lokale Tests

```bash
python -m pytest aufgaben/a12_bestellung -v
```

Musterlösung: `musterloesungen/a12_bestellung.py`.
