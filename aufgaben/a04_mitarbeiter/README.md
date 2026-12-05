# Aufgabe 04 – Abstrakte Klassen: Mitarbeiter

## Aufgabenstellung
Implementiere eine gemeinsame abstrakte Basisklasse für Mitarbeiter mit zwei unterschiedlichen Gehaltsmodellen.

## Klasse `Mitarbeiter`
Konstruktor: `Mitarbeiter(name)`. Attribut `name` (String).

- `gehalt()` ist abstrakt und liefert in den Unterklassen das Gehalt als Zahl.
- `bericht()` ist abstrakt, enthält jedoch eine Default-Implementierung mit dem Rückgabewert `Mitarbeiter: {name}`.
- Die Klasse darf nicht direkt instanziierbar sein.

## Klasse `Angestellter`
Erbt von `Mitarbeiter`. Konstruktor: `Angestellter(name, monatsgehalt)`. Zusätzliches Attribut `monatsgehalt` (Zahl, EUR).

`gehalt()` liefert das Monatsgehalt unverändert.

## Klasse `Stundenkraft`
Erbt von `Mitarbeiter`. Konstruktor: `Stundenkraft(name, stunden, stundensatz)`.

| Attribut | Bedeutung |
|---|---|
| `stunden` | Anzahl der Arbeitsstunden (Zahl) |
| `stundensatz` | Vergütung pro Stunde in EUR (Zahl) |

`gehalt()` liefert das Produkt aus Stunden und Stundensatz.

## Gemeinsame Anforderungen
Beide Unterklassen implementieren `bericht()` und ergänzen den Grundbericht der Basisklasse um `, Gehalt: {gehalt} EUR`. Der Betrag entspricht dem Rückgabewert von `gehalt()`, ohne zusätzliche Rundung oder erzwungene Nachkommastellen. Für ungültige Eingaben ist keine besondere Behandlung vorgegeben.

## Beispieltests
```python
a = Angestellter("Eva", 2000)
b = Stundenkraft("Max", 20, 15)
print(a.gehalt())
print(a.bericht())
print(b.gehalt())
print(b.bericht())
```
Erwartete Ausgabe:
```text
2000
Mitarbeiter: Eva, Gehalt: 2000 EUR
300
Mitarbeiter: Max, Gehalt: 300 EUR
```

## Abgabe und Testausführung
- Implementiere ausschließlich in `loesung.py`.
- Verwende keine eigenen `print()`- oder `input()`-Aufrufe und führe keine Beispieltests in der Lösungsdatei aus. Die Methoden müssen Werte zurückgeben.
- Achte bei Strings exakt auf Groß-/Kleinschreibung, Leerzeichen und Einheiten. Platzhalter in geschweiften Klammern stehen für die jeweiligen Werte.
- Starte in PyCharm `test_loesung.py` mit pytest oder im Projektverzeichnis:

```bash
python -m pytest aufgaben/a04_mitarbeiter -v
```
