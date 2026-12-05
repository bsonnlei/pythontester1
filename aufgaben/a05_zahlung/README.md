# Zahlungsmethoden

Abstrakte Klasse `Zahlungsmethode` mit abstrakter Methode `bezahlen(betrag)`. `Barzahlung` und `Kartenzahlung` erben davon. Beide haben einen parameterlosen Konstruktor. `bezahlen(20)` liefert `Bar: 20 EUR` bzw. `Karte: 20 EUR`. Funktion `kassieren(methode, betrag)` ruft polymorph `bezahlen` auf und gibt dessen Ergebnis zurück. Keine Typabfragen in kassieren.

Schreibe keine eigene Ein- oder Ausgabe. Gib die geforderten Werte zurück.
