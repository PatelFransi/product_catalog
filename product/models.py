# products/models.py
from django.db import models
from django.core.exceptions import ValidationError


class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField()
    category = models.CharField(max_length=50)

    class Meta:
        db_table = "product"

    def clean(self):
        if self.price <= 0:
            raise ValidationError("Price must be greater than 0.")

    def __str__(self):
        return self.name
