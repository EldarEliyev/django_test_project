from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()

    def has_stock(self):
        return self.stock > 0
    
    def __str__(self):
        return self.name 