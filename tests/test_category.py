import pytest

from src.category import Category, CategoryIterator
from src.product import Product


def test_category_init(first_category, second_category):
    assert first_category.name == "Смартфоны"
    assert first_category.description.startswith("Смартфоны, как средство")
    assert first_category.product_count == 3
    assert first_category.category_count >= 2


def test_add_product(first_category):
    initial_count = first_category.product_count
    p = Product("Новый", "Описание", 1000, 1)
    first_category.add_product(p)
    assert first_category.product_count == initial_count + 1


def test_products_getter(first_category):
    result = first_category.products
    assert isinstance(result, str)
    assert "Oppo, 34999 руб. Остаток: 4 шт.\n" in result
    assert "Oppo, 24999 руб. Остаток: 5 шт.\n" in result


def test_products_getter_empty():
    empty_cat = Category("Пустая", "Описание")
    assert empty_cat.products == ""


def test_category_str(first_category):
    # В first_category два продукта: quantity=4 и quantity=5 => итого 9
    assert str(first_category) == "Смартфоны, количество продуктов: 9 шт."


def test_products_getter_uses_str(first_category):
    # Геттер теперь использует str(product)
    result = first_category.products
    assert "Oppo, 34999 руб. Остаток: 4 шт.\n" in result
    assert "Oppo, 24999 руб. Остаток: 5 шт.\n" in result


def test_category_iterator(first_category):
    products = list(CategoryIterator(first_category))
    assert len(products) == 2
    assert products[0].name == "Oppo"
    assert products[1].name == "Oppo"


def test_add_product_invalid_type(first_category):
    with pytest.raises(TypeError):
        first_category.add_product("not a product")
    with pytest.raises(TypeError):
        first_category.add_product(123)


def test_middle_price(first_category):
    # В first_category два продукта с ценами 34999 и 24999
    # Среднее = (34999 + 24999) / 2 = 29999
    assert first_category.middle_price() == 29999


def test_middle_price_empty():
    from src.category import Category

    empty_cat = Category("Пустая", "Описание")
    assert empty_cat.middle_price() == 0
