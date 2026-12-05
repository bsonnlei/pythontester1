# Klassen und Vererbung – Elektronikgeräte

Implementiere alle Klassen in einer einzigen Python-Datei.
- `Elektronikgeraet` ist eine abstrakte Basisklasse mit `hersteller` und `leistung` (Watt).
- `einschalten()` ist abstrakt. `status_bericht()` ist ebenfalls abstrakt, besitzt aber eine Default-Implementierung für die Grunddaten.
- `Laptop` erbt davon und besitzt zusätzlich `name` und `akku_kapazitaet` (Ah).
- Implementiere `einschalten()`, `status_bericht()` und `zuklappen()`.

| Test | Resultat |
|---|---|
| `Laptop("Lenovo", 5000, "R1", 50).zuklappen()` | Das Gerät R1 ist nun abgeschaltet |
| `Laptop("Lenovo", 5100, "X1", 35).status_bericht()` | Das Gerät von Lenovo hat eine Leistung von 5100W heißt X1 und besitzt einen Akku mit 35Ah |
| `Laptop("Lenovo", 5000, "R1", 50).einschalten()` | Das Gerät R1 ist nun aktiv |

Quelle: bereitgestellter Moodle-Screenshot. Klassenname gemäß erster Aufzählung (`Elektronikgeraet`); die zusätzlichen lokalen Tests sind selbst erstellt, nicht die versteckten Moodle-Tests.

Schreibe keine eigene Ein- oder Ausgabe. Gib die geforderten Werte zurück.
