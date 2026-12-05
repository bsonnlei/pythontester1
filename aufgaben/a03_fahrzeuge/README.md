# Aufgabe 03 – Vererbung: Fahrzeuge

## Aufgabenstellung
Implementiere eine allgemeine Fahrzeugklasse und erweitere sie um ein Elektroauto. Vermeide doppelte Implementierungen durch Verwendung von `super()`.

## Klasse `Fahrzeug`
Konstruktor: `Fahrzeug(hersteller, leistung)`.

| Attribut | Bedeutung |
|---|---|
| `hersteller` | Herstellername (String) |
| `leistung` | Leistung in kW (Zahl) |

`beschreibung()` liefert den String `{hersteller} mit {leistung}kW`. Die Klasse ist konkret und direkt instanziierbar.

## Klasse `Elektroauto`
Erbt von `Fahrzeug`. Konstruktor: `Elektroauto(hersteller, leistung, akku)`. Zusätzliches Attribut `akku`: Akkukapazität in kWh (Zahl).

| Methode | Rückgabe |
|---|---|
| `beschreibung()` | Beschreibung der Basisklasse, ergänzt um ` und {akku}kWh Akku` |
| `laden()` | `Akku wird geladen` |

Verwende `super()` zur Initialisierung der geerbten Attribute und zur Wiederverwendung der Beschreibung. Ein Ladezustand oder eine Eingabevalidierung ist nicht gefordert.

## Beispieltests
```python
print(Fahrzeug("VW", 150).beschreibung())
print(Elektroauto("VW", 150, 77).beschreibung())
print(Elektroauto("Kia", 100, 50).beschreibung())
print(Elektroauto("VW", 150, 77).laden())
```
Erwartete Ausgabe:
```text
VW mit 150kW
VW mit 150kW und 77kWh Akku
Kia mit 100kW und 50kWh Akku
Akku wird geladen
```

## Abgabe und Testausführung
- Implementiere ausschließlich in `loesung.py`.
- Verwende keine eigenen `print()`- oder `input()`-Aufrufe und führe keine Beispieltests in der Lösungsdatei aus. Die Methoden müssen Werte zurückgeben.
- Achte bei Strings exakt auf Groß-/Kleinschreibung, Leerzeichen und Einheiten. Platzhalter in geschweiften Klammern stehen für die jeweiligen Werte.
- Starte in PyCharm `test_loesung.py` mit pytest oder im Projektverzeichnis:

```bash
python -m pytest aufgaben/a03_fahrzeuge -v
```
