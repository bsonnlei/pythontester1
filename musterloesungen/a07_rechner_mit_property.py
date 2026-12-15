from abc import ABC, abstractmethod


class Rechenart(ABC):
    @abstractmethod
    def berechne(self, a: float, b: float) -> float:
        pass


class Addition(Rechenart):
    def berechne(self, a: float, b: float) -> float:
        return a + b


class Multiplikation(Rechenart):
    def berechne(self, a: float, b: float) -> float:
        return a * b


class Rechner:
    def __init__(self, a: float = 8, b: float = 4, rechenart=None) -> None:
        self.a = a
        self.b = b
        if isinstance(rechenart, Rechenart):
            self.rechenart = rechenart
        else:
            self.rechenart = Addition()

    def setze_rechenart(self, rechenart):
        self.rechenart = rechenart

    def berechne(self) -> float:
        return self.rechenart.berechne(self.a, self.b)

    @property
    def a(self) -> float:
        return self.__a

    @a.setter
    def a(self, wert: float) -> None:
        self.__a = wert

    @property
    def b(self) -> float:
        return self.__b

    @b.setter
    def b(self, wert: float) -> None:
        self.__b = wert
