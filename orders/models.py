import uuid
import time
from django.db import models
from django.core.exceptions import ValidationError
from users.models import User
from product.models import Product


class Order(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="orders",
        db_column="userid"
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="orders",
        db_column="productid"
    )
    quantity = models.PositiveIntegerField()
    
    # Unix timestamp fields
    order_date = models.BigIntegerField(default=int(time.time() * 1000))
    createdAt = models.BigIntegerField(default=int(time.time() * 1000))
    updatedAt = models.BigIntegerField(default=int(time.time() * 1000))
    
    class Meta:
        db_table = "order"
        ordering = ["-order_date"]
    
    def clean(self):
        """Validate that product has sufficient stock"""
        if self.product and self.quantity:
            if self.quantity > self.product.stock_quantity:
                raise ValidationError(
                    f"Insufficient stock. Available: {self.product.stock_quantity}, "
                    f"Requested: {self.quantity}"
                )
    
    def save(self, *args, **kwargs):
        """Override save to validate stock and update product stock"""
        # Full clean to run all validations
        self.full_clean()
        
        # Check stock availability
        if self.quantity > self.product.stock_quantity:
            raise ValidationError(
                f"Insufficient stock. Available: {self.product.stock_quantity}, "
                f"Requested: {self.quantity}"
            )
        
        # If this is a new order, update the product stock
        if not self.pk:
            self.product.stock_quantity -= self.quantity
            self.product.save()
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Order {self.id} - {self.user.username} - {self.product.name} x{self.quantity}"

