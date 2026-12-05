# Aufgabe 05 – Polymorphismus: Zahlungsmethoden

## Aufgabenstellung
Implementiere unterschiedliche Zahlungsmethoden, die über eine gemeinsame Schnittstelle verwendet werden können. Eine Kassenfunktion soll unabhängig von der konkreten Zahlungsart funktionieren.

## Klasse `Zahlungsmethode`
Abstrakte Basisklasse mit abstrakter Methode `bezahlen(betrag)`. Der Betrag ist eine Zahl in EUR. Die Methode liefert in konkreten Unterklassen einen String. Die Basisklasse ist nicht direkt instanziierbar.

## Konkrete Klassen
Beide Klassen erben von `Zahlungsmethode` und benötigen keine Konstruktorparameter oder zusätzlichen Attribute.

| Klasse | Methode | Rückgabewert |
|---|---|---|
| `Barzahlung` | `bezahlen(betrag)` | `Bar: {betrag} EUR` |
| `Kartenzahlung` | `bezahlen(betrag)` | `Karte: {betrag} EUR` |

## Funktion `kassieren(methode, betrag)`
Diese Funktion steht außerhalb der Klassen. `methode` ist ein Objekt einer konkreten Zahlungsmethode, `betrag` die zu bezahlende Summe. Die Funktion ruft die Methode `bezahlen` des übergebenen Objekts auf und gibt deren Ergebnis unverändert zurück.

Keine Typabfragen mit `isinstance`, `type` oder Fallunterscheidungen nach Zahlungsart. Auch später hinzugefügte Unterklassen müssen ohne Änderung der Funktion funktionieren. Es wird keine echte Zahlung durchgeführt; eine Betragsvalidierung ist nicht gefordert.

## Beispieltests
```python
print(kassieren(Barzahlung(), 20))
print(kassieren(Kartenzahlung(), 35))
```
Erwartete Ausgabe:
```text
Bar: 20 EUR
Karte: 35 EUR
```
Wenn eine weitere Zahlungsmethode für den Betrag 7 beispielsweise `Test 7` zurückgibt, muss `kassieren` ebenfalls genau `Test 7` zurückgeben.

## Abgabe und Testausführung
- Implementiere ausschließlich in `loesung.py`.
- Verwende keine eigenen `print()`- oder `input()`-Aufrufe und führe keine Beispieltests in der Lösungsdatei aus. Die Methoden müssen Werte zurückgeben.
- Achte bei Strings exakt auf Groß-/Kleinschreibung, Leerzeichen und Einheiten. Platzhalter in geschweiften Klammern stehen für die jeweiligen Werte.
- Starte in PyCharm `test_loesung.py` mit pytest oder im Projektverzeichnis:

```bash
python -m pytest aufgaben/a05_zahlung -v
```
