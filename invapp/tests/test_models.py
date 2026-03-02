from django.test import TestCase
from django.core.exceptions import ValidationError
from invapp.models import Products

class ProductTest(TestCase):
    def setUp(self):
        self.product=Products('BN01', 'Banana', 'Fruit', 100.00, 10)

    def test_in_stock(self):
        self.assertTrue(self.product.in_stock)

        self.product.quantity=0
        self.assertFalse(self.product.in_stock)
    def test_discount(self):
        self.assertEqual(self.product.discount(10), 90)
        self.assertEqual(self.product.discount(20), 80)
        self.assertEqual(self.product.discount(0), 100)

    def test_negative_price(self):
        self.product.price=-45
        with self.assertRaises(ValidationError):
            self.product.clean()

