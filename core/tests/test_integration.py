from django.test import TestCase
from core.models import Product

class ProductIntegrationTest(TestCase):
    def test_product_creation(self):
        product = Product.objects.create(name="Laptop",  price=1500, stock=2)
        self.assertEqual(Product.objects.count(), 1)
        self.assertEqual(str(product),  "Laptop")

        