# Aufgabe 02 – Klassen und Kapselung: Bankkonto

## Aufgabenstellung
Implementiere ein Bankkonto, dessen Kontostand nur über definierte Methoden geändert werden kann.

## Klasse `Bankkonto`
Konstruktor: `Bankkonto(inhaber, kontostand)`.

| Attribut | Bedeutung |
|---|---|
| `inhaber` | Öffentlicher Name des Kontoinhabers (String) |
| `__kontostand` | Privater aktueller Kontostand (Zahl) |
| `kontostand` | Lesbare Property ohne Setter, liefert den aktuellen Kontostand |

## Methoden
| Methode | Verhalten | Rückgabe |
|---|---|---|
| `einzahlen(betrag)` | Erhöht den Kontostand um den Betrag | Neuer Kontostand als Zahl |
| `abheben(betrag)` | Verringert den Kontostand um den Betrag | Neuer Kontostand als Zahl |

## Sonderfälle
- Negativer Anfangskontostand: `ValueError`. Null ist erlaubt.
- Einzahlung oder Abhebung mit Betrag kleiner oder gleich null: `ValueError`.
- Abhebung über dem aktuellen Kontostand: `ValueError`. Abhebung des gesamten Guthabens ist erlaubt.
- Bei einer ungültigen Transaktion bleibt der Kontostand unverändert. Der Fehlertext ist nicht vorgegeben.

## Beispieltests
```python
konto = Bankkonto("Max", 100)
print(konto.einzahlen(20))
print(konto.abheben(30))
print(konto.kontostand)
```
Erwartete Ausgabe:
```text
120
90
90
```
`Bankkonto("Max", -1)` muss eine `ValueError`-Exception auslösen. Ebenso `Bankkonto("Max", 100).abheben(101)` und `Bankkonto("Max", 100).einzahlen(0)`.

## Abgabe und Testausführung
- Implementiere ausschließlich in `loesung.py`.
- Verwende keine eigenen `print()`- oder `input()`-Aufrufe und führe keine Beispieltests in der Lösungsdatei aus. Die Methoden müssen Werte zurückgeben.
- Achte bei Strings exakt auf Groß-/Kleinschreibung, Leerzeichen und Einheiten. Platzhalter in geschweiften Klammern stehen für die jeweiligen Werte.
- Starte in PyCharm `test_loesung.py` mit pytest oder im Projektverzeichnis:

```bash
python -m pytest aufgaben/a02_bankkonto -v
```
