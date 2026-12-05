# PythonTrainer

## Einrichtung in PyCharm
1. ZIP entpacken und den Ordner PythonTrainer über File > Open öffnen.
2. Einen Python-Interpreter (Python 3.10 oder neuer) mit virtueller Umgebung `.venv` auswählen bzw. erstellen.
3. Im Terminal `python -m pip install -r requirements.txt` ausführen.
4. In Settings > Tools > Python Integrated Tools pytest als Default test runner auswählen, falls erforderlich.

## Üben
Öffne eine Aufgabe unter `aufgaben`, lies README.md und schreibe ausschließlich in loesung.py.
Rechtsklick auf test_loesung.py > Run pytest oder im Projektterminal z. B.:

```bash
python -m pytest aufgaben/a01_elektronik -v
```

Die leeren Lösungen schlagen zunächst absichtlich fehl. Tests importieren das Lösungsmodul erst im jeweiligen Test, damit fehlende Klassen als einzelne Fehler sichtbar werden. Die Tests sind lokal einsehbar. Es gibt keinen Punkteabzug oder Prüfungsmodus.

Syntaxprüfung ohne Tests: `python -m py_compile aufgaben/a01_elektronik/loesung.py`.
Musterlösungen liegen getrennt unter `musterloesungen`. Erst nach eigenem Versuch ansehen.

## Erweiterung
Kopiere einen Aufgabenordner, vergib einen eindeutigen Namen (z. B. a06_neu), behalte __init__.py und passe README.md, loesung.py und test_loesung.py an. Die relativen Imports bleiben gleich. Alle Tests: `python -m pytest`.
