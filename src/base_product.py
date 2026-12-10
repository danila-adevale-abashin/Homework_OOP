from abc import ABC, abstractmethod

from src.exceptions import ZeroQuantityError


class BaseProduct(ABC):
    """Абстрактный класс для всех продуктов"""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        if quantity == 0:
            raise ZeroQuantityError("Товар с нулевым количеством не может быть добавлен")

        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        if new_price < self.__price:
            answer = input("Понизить цену? (y/n): ")
            if answer.lower() != "y":
                return
        self.__price = new_price

    @abstractmethod
    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "BaseProduct") -> float:
        if type(self) is not type(other):
            raise TypeError("Нельзя складывать товары разных классов")
        return self.price * self.quantity + other.price * other.quantity
