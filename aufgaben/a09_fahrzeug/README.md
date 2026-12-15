# Klassen und Vererbung – Fahrzeug

Implementiere in **einer einzigen Python-Datei** alle Klassen.
Da CodeRunner nur eine Antwortdatei bewertet, werden die Klassen in dieser Aufgabe nicht auf mehrere Module verteilt. (max. erreichbar **10 Punkte**)

- `Fahrzeug` ist eine abstrakte Basisklasse mit den Attributen `marke` und `geschwindigkeit` sowie der abstrakten Methode `bewegen()`. Die Methode `beschreibung()` ist ebenfalls abstrakt, enthält aber Default-Implementierung.
- `Auto` erbt von `Fahrzeug` und besitzt ein zusätzliches Attribut `anzahl_tueren`. Die Methode `bewegen()` wird implementiert. Weiters besitzt die Klasse eine Methode `hupen()`.

**Weitere Anforderung:** Achte bei den Methoden auf die geforderten Rückgabewerte, welche in den Tests erkennbar sind.

Schreibe keine eigene Ein- oder Ausgabe und rufe keine Testfunktion auf. Die Tests werden von CodeRunner selbständig ergänzt.

**Hinweis:** Achtung mit jeder fehlerhaften Prüfung werden 10 Prozent weniger Punkte erreichbar. Die Vorabprüfung (auf korrekte Syntax) kann jedoch ohne Punkteabzug mehrmals durchgeführt werden.

**Zum Beispiel:**

| Test | Resultat |
| --- | --- |
| `a = Auto("VW", 50, 4)`<br>`print(a.hupen())` | `Tüt Tüt` |
| `a = Auto("VW", 50, 4)`<br>`print(a.beschreibung())` | `Das Fahrzeug mit der Marke VW hat eine Geschwindigkeit von 50km/h und besitzt 4 Türen` |
| `a = Auto("VW", 50, 4)`<br>`print(a.bewegen())` | `VW fährt gerade` |

---

```bash
python -m pytest aufgaben/a09_fahrzeug -v
```

Musterlösung: `musterloesungen/a09_fahrzeug.py`.
