# Python vs. Java – OOP Cheat Sheet

Lernunterlage für CodeRunner: objektorientierte Programmierung, Vererbung und abstrakte Klassen.

## 1. Decorators und Java-Äquivalente

| Python | Java | Beschreibung |
|---|---|---|
| `@abstractmethod` | `abstract` | Abstrakte Methode, die eine konkrete Unterklasse implementieren muss. |
| `@staticmethod` | `static` | Kein automatisch übergebenes `self` oder `cls`. |
| `@classmethod` | Kein direktes Äquivalent | Erhält die aufrufende Klasse als `cls`. |
| `@property` | Getter | Lesender Zugriff über eine Methode. |
| `@name.setter` | Setter | Kontrolliertes Setzen einer Eigenschaft. |
| `@name.deleter` | Kein direktes Äquivalent | Kontrolliertes Löschen einer Eigenschaft. |
| `@override` | `@Override` | Kennzeichnet das Überschreiben einer geerbten Methode. |
| `@final` | `final` | Methode soll nicht überschrieben bzw. Klasse nicht erweitert werden. |
| `@overload` | Methodenüberladung | Unterschiedliche Signaturen für die statische Typprüfung. |
| `@dataclass` | `record` (teilweise) | Generiert Initialisierung und weitere Standardmethoden. |
| `@deprecated` | `@Deprecated` | Kennzeichnet veraltete Methoden oder Klassen. |

## 2. Sichtbarkeit und Kapselung

Python verwendet hierfür keine Decorators.

| Python | Java | Beschreibung |
|---|---|---|
| `name` | `public` | Öffentlich zugänglich. |
| `_name` | `protected` (ähnlich) | Konvention für interne Verwendung. |
| `__name` | `private` (ähnlich) | Erschwerter Zugriff durch Name Mangling. |
| – | Package-private | Zugriff innerhalb eines Java-Packages. |

**Achtung:** Python erzwingt diese Zugriffsbeschränkungen nicht wie Java. Auch `__name` ist kein echtes `private`.

## 3. Abstrakte Klassen und Methoden

### Python

```python
from abc import ABC, abstractmethod

class Elektronikgeraet(ABC):
    @abstractmethod
    def einschalten(self):
        pass
```

### Java

```java
public abstract class Elektronikgeraet {
    public abstract void einschalten();
}
```

- `ABC` steht für Abstract Base Class.
- Klassen mit nicht implementierten abstrakten Methoden können nicht instanziiert werden.
- Abstrakte Klassen dürfen normale Methoden, Attribute und Konstruktoren enthalten.
- Abstrakte Methoden dürfen in Python sogar eine Implementierung enthalten.

## 4. Methodenarten

### Instanzmethode

```python
class Laptop:
    def einschalten(self):
        print("Laptop startet")
```

```java
public class Laptop {
    public void einschalten() {
        System.out.println("Laptop startet");
    }
}
```

Aufruf: `laptop.einschalten()`

### `@staticmethod`

```python
class Rechner:
    @staticmethod
    def addieren(a, b):
        return a + b
```

```java
public class Rechner {
    public static int addieren(int a, int b) {
        return a + b;
    }
}
```

Aufruf: `Rechner.addieren(5, 3)`

### `@classmethod`

```python
class Laptop:
    hersteller = "Lenovo"

    @classmethod
    def get_hersteller(cls):
        return cls.hersteller
```

Java (ähnliche Umsetzung):

```java
public class Laptop {
    static String hersteller = "Lenovo";

    public static String getHersteller() {
        return hersteller;
    }
}
```

Java besitzt kein direktes Äquivalent zu `cls`.

| Eigenschaft | Instanzmethode | `@classmethod` | `@staticmethod` |
|---|---|---|---|
| Erster Parameter | `self` | `cls` | Keiner vorgeschrieben |
| Automatischer Instanzbezug | Ja | Nein | Nein |
| Automatischer Klassenbezug | Über `self` | Ja | Nein |
| Ohne Instanz aufrufbar | Nein | Ja | Ja |
| Java-Äquivalent | Normale Methode | – | `static` |

## 5. Getter und Setter

### `@property` und `@name.setter`

```python
class Laptop:
    def __init__(self, preis):
        self.preis = preis

    @property
    def preis(self):
        return self.__preis

    @preis.setter
    def preis(self, wert):
        if wert < 0:
            raise ValueError("Ungültiger Preis")
        self.__preis = wert
```

```java
public class Laptop {
    private double preis;

    public Laptop(double preis) {
        setPreis(preis);
    }

    public double getPreis() {
        return preis;
    }

    public void setPreis(double wert) {
        if (wert < 0) {
            throw new IllegalArgumentException();
        }
        this.preis = wert;
    }
}
```

| Aktion | Python | Java |
|---|---|---|
| Objekt erzeugen | `Laptop(500)` | `new Laptop(500)` |
| Getter | `laptop.preis` | `laptop.getPreis()` |
| Setter | `laptop.preis = 600` | `laptop.setPreis(600)` |

Ohne Setter ist eine Property über diesen Namen nur lesbar. `@preis.deleter` kann zusätzlich das Verhalten bei `del laptop.preis` definieren.

## 6. Vererbung und Überschreiben

### `@override`

```python
from typing import override

class Laptop(Elektronikgeraet):
    @override
    def einschalten(self):
        print("Laptop startet")
```

```java
public class Laptop extends Elektronikgeraet {
    @Override
    public void einschalten() {
        System.out.println("Laptop startet");
    }
}
```

In beiden Sprachen optional. Python unterstützt `@override` ab 3.12; die Prüfung erfolgt durch statische Typprüfungswerkzeuge.

### `@final`

```python
from typing import final

class Elektronikgeraet:
    @final
    def ausschalten(self):
        print("Gerät ausgeschaltet")
```

```java
public class Elektronikgeraet {
    public final void ausschalten() {
        System.out.println("Gerät ausgeschaltet");
    }
}
```

| Python | Java |
|---|---|
| Statische Typprüfung | Compilerprüfung |
| Zur Laufzeit weiterhin überschreibbar | Überschreiben verboten |
| Auch für Klassen verwendbar | Auch für Klassen verwendbar |

## 7. Weitere Decorators

### `@overload`

```python
from typing import overload

class Rechner:
    @overload
    def addieren(self, a: int, b: int) -> int: ...

    @overload
    def addieren(self, a: str, b: str) -> str: ...

    def addieren(self, a, b):
        return a + b
```

```java
public class Rechner {
    public int addieren(int a, int b) {
        return a + b;
    }
    public String addieren(String a, String b) {
        return a + b;
    }
}
```

Python besitzt nur eine tatsächliche Implementierung; Java kann mehrere Implementierungen mit unterschiedlichen Signaturen besitzen.

### `@dataclass`

```python
from dataclasses import dataclass

@dataclass
class Laptop:
    hersteller: str
    preis: float
```

```java
public record Laptop(String hersteller, double preis) {}
```

Python generiert standardmäßig `__init__`, `__repr__` und `__eq__`. Dataclasses sind standardmäßig veränderbar; `@dataclass(frozen=True)` verhindert gewöhnliche Attributzuweisungen.

### `@deprecated`

```python
from warnings import deprecated

class Laptop:
    @deprecated("Verwende starten()")
    def einschalten(self):
        pass
```

```java
public class Laptop {
    @Deprecated
    public void einschalten() {}
}
```

## 8. Weitere OOP-Schlüsselbegriffe

| Python | Java | Bedeutung |
|---|---|---|
| `self` | `this` | Aktuelle Instanz |
| `cls` | – | Aufrufende Klasse |
| `__init__()` | Konstruktor | Initialisierung |
| `super()` | `super` | Zugriff entlang der Vererbungshierarchie |
| `class Laptop(Geraet):` | `class Laptop extends Geraet` | Vererbung |
| `class Geraet(ABC):` | `abstract class Geraet` | Abstrakte Basisklasse (mit abstrakten Methoden) |
| `class A(B, C):` | – | Mehrfachvererbung von Klassen |
| `Protocol` | `interface` (ähnlich) | Schnittstelle |
| `isinstance(obj, Laptop)` | `obj instanceof Laptop` | Objekttyp prüfen |
| `issubclass(A, B)` | `B.class.isAssignableFrom(A.class)` | Klassenbeziehung prüfen |
| `__str__()` | `toString()` | Textdarstellung |
| `__eq__()` | `equals()` | Objektvergleich |
| `__hash__()` | `hashCode()` | Hashwert |
| `None` | `null` | Kein Wert |
| `raise` | `throw` | Exception auslösen |
| `except` | `catch` | Exception abfangen |
| `pass` | `{ }` | Leerer Anweisungsblock |
| `Final` (Typannotation) | `final` | Variable soll nicht neu zugewiesen werden |

## 9. Import-Übersicht

| Decorator | Import | Python-Version |
|---|---|---|
| `@abstractmethod` | `from abc import abstractmethod` | 2.6+ |
| `ABC` (Basisklasse) | `from abc import ABC` | 3.4+ |
| `@staticmethod` | Kein Import | 2.2+ |
| `@classmethod` | Kein Import | 2.2+ |
| `@property` | Kein Import | 2.2+ |
| `@name.setter` | Kein Import | 2.6+ |
| `@name.deleter` | Kein Import | 2.6+ |
| `@overload` | `from typing import overload` | 3.5+ |
| `@dataclass` | `from dataclasses import dataclass` | 3.7+ |
| `@final` | `from typing import final` | 3.8+ |
| `@override` | `from typing import override` | 3.12+ |
| `@deprecated` | `from warnings import deprecated` | 3.13+ |

## 10. Komplettbeispiel für CodeRunner

Eigenständiges Übungsbeispiel, keine wortgetreue Rekonstruktion der Moodle-Aufgabe.

```python
from abc import ABC, abstractmethod

class Elektronikgeraet(ABC):
    def __init__(self, hersteller):
        self.__hersteller = hersteller

    @property
    def hersteller(self):
        return self.__hersteller

    @abstractmethod
    def einschalten(self):
        pass

    @staticmethod
    def kategorie():
        return "Elektronik"

class Laptop(Elektronikgeraet):
    def __init__(self, hersteller, preis):
        super().__init__(hersteller)
        self.preis = preis

    @property
    def preis(self):
        return self.__preis

    @preis.setter
    def preis(self, wert):
        if wert < 0:
            raise ValueError("Ungültiger Preis")
        self.__preis = wert

    def einschalten(self):
        return "Laptop startet"

    def __str__(self):
        return f"{self.hersteller}: {self.preis} EUR"
```

### Verwendung

```python
laptop = Laptop("Lenovo", 1000)
print(laptop.hersteller)
print(laptop.preis)
print(laptop.einschalten())
print(Laptop.kategorie())
laptop.preis = 1200
print(laptop)
```

### Ausgabe

```text
Lenovo
1000
Laptop startet
Elektronik
Lenovo: 1200 EUR
```

## 11. Merksätze für die Prüfung

| Konzept | Merksatz |
|---|---|
| Abstraktion | `ABC` und `@abstractmethod` definieren Vorgaben für Unterklassen. |
| Kapselung | `__attribut` erschwert direkten Zugriff. |
| Vererbung | `class Kind(Eltern)` übernimmt Eigenschaften und Methoden. |
| Polymorphismus | Unterklassen können dieselbe Methode unterschiedlich implementieren. |
| Getter | `@property` ermöglicht lesenden Zugriff. |
| Setter | `@attribut.setter` ermöglicht kontrollierten Schreibzugriff. |
| Instanzmethode | Arbeitet mit `self`. |
| Klassenmethode | Arbeitet mit `cls`. |
| Statische Methode | Benötigt weder `self` noch `cls`. |
| Initialisierung | `__init__()` initialisiert die Instanz. |
| Oberklasse | `super().__init__()` ruft bei einfacher Vererbung den Initialisierer der Oberklasse auf. |
| Überschreiben | Gleicher Methodenname in der Unterklasse; `@override` ist optional. |

**Prüfungsschwerpunkt:** Abschnitte 2 bis 6 und das Komplettbeispiel.
