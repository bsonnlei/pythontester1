# Bankkonto

Implementiere `Bankkonto(inhaber, kontostand)` mit öffentlichem Attribut `inhaber`, privatem Attribut `__kontostand` und lesbarer Property `kontostand`. `einzahlen(betrag)` und `abheben(betrag)` geben den neuen Kontostand zurück. Bei Beträgen <= 0 oder Abhebung über dem Kontostand: ValueError, Kontostand unverändert. Anfangsstand darf nicht negativ sein (sonst ValueError).

Beispiel: `Bankkonto("Max", 100).einzahlen(20)` ergibt `120`.

Schreibe keine eigene Ein- oder Ausgabe. Gib die geforderten Werte zurück.
