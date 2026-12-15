# Rechner mit austauschbarer Rechenart

Implementiere in **einer Python-Datei** die Klassen `Rechenart`, `Addition`, `Multiplikation` und `Rechner`.
Da CodeRunner nur eine Antwortdatei bewertet, werden die Klassen in dieser Aufgabe nicht auf mehrere Module aufgeteilt.

**Basisanforderungen:** (max. erreichbar **12 Punkte**)

- Die abstrakte Klasse `Rechenart` definiert die Methode `berechne(self, a: float, b: float) -> float`.
- Die Klasse `Addition` liefert für die Methode `berechne` `a + b`;
- Die Klasse `Multiplikation` liefert für die Methode `berechne` `a * b`.
- Die Klasse `Rechner` hat den Konstruktor `__init__(self, a: float = 8, b: float = 4, rechenart=None)`.
  - Wurde keine oder keine passende Rechenart übergeben, wird `Addition()` verwendet.
  - Die Methode `setze_rechenart(rechenart)` ersetzt die Rechenart zur Laufzeit.
  - Die Methode `berechne()` delegiert an die aktuell gesetzte Rechenart.

**Weitere Anforderung:** (max. erreichbar **2 Zusatzpunkte**)

- Implementiere für `a` und `b` pythonische Properties mit `@property` und `@<attribut>.setter`.
- Achte darauf, dass Getter und Setter jeweils `float`-Typannotationen besitzen.

Schreibe **keine** eigene Ein- oder Ausgabe und rufe keine Testfunktion auf. Die Tests werden von CodeRunner selbständig ergänzt.

**Hinweis:** Achtung mit jeder fehlerhaften Prüfung werden 10 Prozent weniger Punkte erreichbar. Die Vorabprüfung (auf korrekte Syntax) kann jedoch ohne Punkteabzug mehrmals durchgeführt werden.

**Zum Beispiel:**

| Test | Resultat |
| --- | --- |
| `rechner = Rechner()`<br>`print(rechner.berechne())` | `12` |
| `rechner = Rechner(8, 4, Addition())`<br>`rechner.setze_rechenart(Multiplikation())`<br>`print(rechner.berechne())` | `32` |

---

## Hinweise zur lokalen Übung (nicht Teil der Originalangabe)

A07 enthält die vollständige Aufgabenstellung einschließlich der Zusatzanforderung. Implementiere den gesamten Code selbst in `loesung.py`. Die lokalen pytest-Tests sind ohne Punkteabzug wiederholbar; die originalen versteckten CodeRunner-Tests sind nicht bekannt.

```bash
python -m pytest aufgaben/a07_rechner_mit_property -v
```

Musterlösung: `musterloesungen/a07_rechner_mit_property.py`.
