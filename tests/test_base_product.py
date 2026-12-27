import pytest

from src.base_product import BaseProduct


def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct("A", "B", 100, 1)


def test_base_product_zero_quantity():
    with pytest.raises(ValueError, match="Товар с нулевым количеством не может быть добавлен"):
        # Создаём через наследника, так как BaseProduct абстрактный
        from src.product import Product

        Product("A", "B", 100, 0)
