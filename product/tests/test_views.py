from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from product.models import Product
from product.serializers import ProductSerializer


class ProductViewSetTests(APITestCase):

    def setUp(self):
        # Create sample product
        self.product = Product.objects.create(
            name="Laptop",
            description="Strong laptop",
            price=1000.00,
            stock_quantity=5,
            category="Electronics",
        )

        self.list_url = reverse("products-list")
        self.detail_url = reverse("products-detail", args=[self.product.id])
        print(self.list_url)
        print(self.detail_url)

    # GET LIST
    def test_get_product_list(self):
        response = self.client.get(self.list_url)

        expected = ProductSerializer(Product.objects.all(), many=True).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected)

    # GET SINGLE PRODUCT
    def test_get_single_product(self):
        response = self.client.get(self.detail_url)

        expected = ProductSerializer(self.product).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected)

    # CREATE PRODUCT
    def test_create_product(self):
        data = {
            "name": "Phone",
            "description": "Smart phone",
            "price": 500.00,
            "stock_quantity": 10,
            "category": "Electronics",
        }

        response = self.client.post(self.list_url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)
        self.assertEqual(Product.objects.last().name, "Phone")

    # UPDATE PRODUCT
    def test_update_product(self):
        data = {
            "name": "Updated Laptop",
            "description": "Updated description",
            "price": 1200.00,
            "stock_quantity": 3,
            "category": "Electronics",
        }

        response = self.client.put(self.detail_url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.product.refresh_from_db()
        self.assertEqual(self.product.name, "Updated Laptop")

    # DELETE PRODUCT
    def test_delete_product(self):
        response = self.client.delete(self.detail_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Product.objects.count(), 0)
