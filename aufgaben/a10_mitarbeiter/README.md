# Klassen und Vererbung – Mitarbeiter

Implementiere in **einer einzigen Python-Datei** alle Klassen.
Da CodeRunner nur eine Antwortdatei bewertet, werden die Klassen in dieser Aufgabe nicht auf mehrere Module verteilt. (max. erreichbar **10 Punkte**)

- `Mitarbeiter` ist eine abstrakte Basisklasse mit den Attributen `name` und `gehalt` sowie der abstrakten Methode `arbeiten()`. Die Methode `beschreibung()` ist ebenfalls abstrakt, enthält aber Default-Implementierung.
- `Manager` erbt von `Mitarbeiter` und besitzt ein zusätzliches Attribut `anzahl_mitarbeiter`. Die Methode `arbeiten()` wird implementiert. Weiters besitzt die Klasse eine Methode `besprechung()`.

**Weitere Anforderung:** Achte bei den Methoden auf die geforderten Rückgabewerte, welche in den Tests erkennbar sind.

Schreibe keine eigene Ein- oder Ausgabe und rufe keine Testfunktion auf. Die Tests werden von CodeRunner selbständig ergänzt.

**Hinweis:** Achtung mit jeder fehlerhaften Prüfung werden 10 Prozent weniger Punkte erreichbar. Die Vorabprüfung (auf korrekte Syntax) kann jedoch ohne Punkteabzug mehrmals durchgeführt werden.

**Zum Beispiel:**

| Test | Resultat |
| --- | --- |
| `a = Manager("Anna", 3500, 5)`<br>`print(a.besprechung())` | `Besprechung beginnt` |
| `a = Manager("Anna", 3500, 5)`<br>`print(a.beschreibung())` | `Der Mitarbeiter mit dem Namen Anna hat ein Gehalt von 3500 Euro und leitet 5 Mitarbeiter` |
| `a = Manager("Anna", 3500, 5)`<br>`print(a.arbeiten())` | `Anna leitet das Team` |

---

## Hinweise zur lokalen Übung (nicht Teil der Prüfungsangabe)

Neu erstellte Übungsaufgabe im Stil von A09. Die lokalen Tests sind ohne Punkteabzug wiederholbar.

```bash
python -m pytest aufgaben/a10_mitarbeiter -v
```

Musterlösung: `musterloesungen/a10_mitarbeiter.py`.
