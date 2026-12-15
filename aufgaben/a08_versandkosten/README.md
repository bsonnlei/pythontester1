# Versandkostenrechner mit austauschbarer Versandart

Implementiere in **einer Python-Datei** die Klassen `Versandart`, `Standardversand`, `Expressversand` und `Versandkostenrechner`.
Da CodeRunner nur eine Antwortdatei bewertet, werden die Klassen in dieser Aufgabe nicht auf mehrere Module aufgeteilt.

**Basisanforderungen:** (max. erreichbar **12 Punkte**)

- Die abstrakte Klasse `Versandart` definiert die abstrakte Methode `berechne(self, gewicht: float, entfernung: float) -> float`.
- Die Klasse `Standardversand` liefert für die Methode `berechne` die Versandkosten `2 + gewicht * 0.5 + entfernung * 0.1`.
- Die Klasse `Expressversand` liefert für die Methode `berechne` die Versandkosten `5 + gewicht * 1.5 + entfernung * 0.2`.
- Die Klasse `Versandkostenrechner` hat den Konstruktor `__init__(self, gewicht: float = 4, entfernung: float = 20, versandart=None)`.
  - Wurde keine oder keine passende Versandart übergeben, wird `Standardversand()` verwendet.
  - Die Methode `setze_versandart(versandart)` ersetzt die Versandart zur Laufzeit.
  - Die Methode `berechne()` delegiert an die aktuell gesetzte Versandart.

Schreibe **keine** eigene Ein- oder Ausgabe und rufe keine Testfunktion auf. Die Tests werden von CodeRunner selbständig ergänzt.

**Hinweis:** Achtung mit jeder fehlerhaften Prüfung werden 10 Prozent weniger Punkte erreichbar. Die Vorabprüfung (auf korrekte Syntax) kann jedoch ohne Punkteabzug mehrmals durchgeführt werden.

**Zum Beispiel:**

| Test | Resultat |
| --- | --- |
| `rechner = Versandkostenrechner()`<br>`print(rechner.berechne())` | `6.0` |
| `rechner = Versandkostenrechner(4, 20, Standardversand())`<br>`rechner.setze_versandart(Expressversand())`<br>`print(rechner.berechne())` | `15.0` |

---

## Hinweise zur lokalen Übung (nicht Teil der simulierten Prüfungsangabe)

A08 ist eine neu erstellte Übungsaufgabe im Stil von A06, ohne Properties. Implementiere den gesamten Code selbst in `loesung.py`. Die lokalen pytest-Tests sind ohne Punkteabzug wiederholbar.

```bash
python -m pytest aufgaben/a08_versandkosten -v
```

Musterlösung: `musterloesungen/a08_versandkosten.py`.
