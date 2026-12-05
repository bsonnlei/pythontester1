# Aufgabe 01 – Klassen und Vererbung: Elektronikgeräte

## Aufgabenstellung
Implementiere eine abstrakte Basisklasse für Elektronikgeräte und eine konkrete Unterklasse für Laptops. Alle Klassen gehören in `loesung.py`.

## Klasse `Elektronikgeraet`
Die Klasse ist abstrakt. Konstruktor: `Elektronikgeraet(hersteller, leistung)`.

| Attribut | Bedeutung | Beispiel |
|---|---|---|
| `hersteller` | Herstellername (String) | `"Lenovo"` |
| `leistung` | Leistung in Watt (Zahl) | `5000` |

- `einschalten()` ist eine abstrakte Methode.
- `status_bericht()` ist ebenfalls abstrakt, besitzt aber eine Default-Implementierung. Sie liefert einen String im Format `Das Gerät von {hersteller} hat eine Leistung von {leistung}W`.
- Die Basisklasse darf nicht direkt instanziierbar sein.

## Klasse `Laptop`
Erbt von `Elektronikgeraet`. Konstruktor: `Laptop(hersteller, leistung, name, akku_kapazitaet)`.

| Zusätzliches Attribut | Bedeutung | Beispiel |
|---|---|---|
| `name` | Modellname (String) | `"R1"` |
| `akku_kapazitaet` | Akkukapazität in Ah (Zahl) | `50` |

| Methode | Rückgabewert (String) |
|---|---|
| `einschalten()` | `Das Gerät {name} ist nun aktiv` |
| `zuklappen()` | `Das Gerät {name} ist nun abgeschaltet` |
| `status_bericht()` | Grunddaten der Basisklasse, ergänzt um ` heißt {name} und besitzt einen Akku mit {akku_kapazitaet}Ah` |

Verwende die vorhandene Default-Implementierung für die Grunddaten. Eine zusätzliche Speicherung des Ein-/Aus-Zustands ist nicht gefordert. Für ungültige Eingaben ist kein besonderes Verhalten vorgegeben.

## Beispieltests
```python
a = Laptop("Lenovo", 5000, "R1", 50)
print(a.zuklappen())
a = Laptop("Lenovo", 5100, "X1", 35)
print(a.status_bericht())
a = Laptop("Lenovo", 5000, "R1", 50)
print(a.einschalten())
```
Erwartete Ausgabe:
```text
Das Gerät R1 ist nun abgeschaltet
Das Gerät von Lenovo hat eine Leistung von 5100W heißt X1 und besitzt einen Akku mit 35Ah
Das Gerät R1 ist nun aktiv
```
Die Texte müssen auch für andere Hersteller, Modelle und Zahlen stimmen. Keine Leerzeichen zwischen Zahl und W bzw. Ah.

Quelle: Moodle-Screenshot; lokale Tests sind selbst erstellt, nicht die versteckten Moodle-Tests. Der Screenshot nennt maximal 10 Punkte; lokal erfolgt keine Punktevergabe.

## Abgabe und Testausführung
- Implementiere ausschließlich in `loesung.py`.
- Verwende keine eigenen `print()`- oder `input()`-Aufrufe und führe keine Beispieltests in der Lösungsdatei aus. Die Methoden müssen Werte zurückgeben.
- Achte bei Strings exakt auf Groß-/Kleinschreibung, Leerzeichen und Einheiten. Platzhalter in geschweiften Klammern stehen für die jeweiligen Werte.
- Starte in PyCharm `test_loesung.py` mit pytest oder im Projektverzeichnis:

```bash
python -m pytest aufgaben/a01_elektronik -v
```
