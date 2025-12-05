from django.test import TestCase
from django.core.exceptions import ValidationError
from product.models import Product


class TestProductModel(TestCase):

    def test_str_method(self):
        product = Product(name="Laptop")
        self.assertEqual(str(product), "Laptop")

    def test_price_validation(self):
        product = Product(
            name="Test",
            description="Test product",
            price=0,  # invalid
            stock_quantity=10,
            category="Electronics",
        )

        with self.assertRaises(ValidationError):
            product.full_clean()  # triggers clean()
