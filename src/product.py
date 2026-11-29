from src.base_product import BaseProduct


class ProductMixin:
    """Миксин: печатает информацию о создании объекта"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        print(f"Создан объект {self.__class__.__name__} с параметрами: {self.__repr__()}")

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.name!r}, {self.description!r}, {self.price!r}, {self.quantity!r})"


class Product(ProductMixin, BaseProduct):
    """Конкретный продукт (наследник BaseProduct)"""

    def __init__(self, name, description, price, quantity):
        super().__init__(name, description, price, quantity)

    def __str__(self) -> str:
        return super().__str__()

    @classmethod
    def new_product(cls, product_dict: dict, existing_products: list | None = None) -> "Product":
        """Создает объект Product из словаря"""
        if existing_products:
            for p in existing_products:
                if p.name == product_dict["name"]:
                    p.quantity += product_dict["quantity"]
                    p.price = max(p.price, product_dict["price"])
                    return p
        return cls(
            name=product_dict["name"],
            description=product_dict["description"],
            price=product_dict["price"],
            quantity=product_dict["quantity"],
        )
