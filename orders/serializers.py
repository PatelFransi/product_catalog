from rest_framework import serializers
from .models import Order
from users.models import User
from product.models import Product


class OrderSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)  # <-- make read-only
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than 0.")
        return value

    def validate(self, data):
        product = data.get("product")
        quantity = data.get("quantity")

        if product and quantity:
            if quantity > product.stock_quantity:
                raise serializers.ValidationError(
                    {
                        "quantity": f"Insufficient stock. Available: {product.stock_quantity}, "
                        f"Requested: {quantity}"
                    }
                )
        return data

    def create(self, validated_data):
        product = validated_data["product"]
        quantity = validated_data["quantity"]

        if quantity > product.stock_quantity:
            raise serializers.ValidationError(
                {
                    "quantity": f"Insufficient stock. Available: {product.stock_quantity}, "
                    f"Requested: {quantity}"
                }
            )

        # user is automatically set in perform_create()
        order = Order.objects.create(**validated_data)
        return order

    class Meta:
        model = Order
        fields = "__all__"
        read_only_fields = ("id", "user", "order_date", "createdAt", "updatedAt")
