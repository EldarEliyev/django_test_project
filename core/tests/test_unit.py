from django.test import SimpleTestCase
from core.models import Product


class ProductUnitTest(SimpleTestCase):
    def test_has_stock_logic(self):
        product = Product(name="Test",  price=10, stock=5)
        self.assertTrue(product.has_stock())


        