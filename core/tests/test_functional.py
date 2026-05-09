from django.test import TestCase
from django.urls import reverse

class ProductFunctionalTest(TestCase):
    def test_product_list_view(self):
        response =  self.client.get("/")
        self.assertEqual(response.status_code,  200)


        