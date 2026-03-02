from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
class Products(models.Model):
    id=models.CharField(max_length=10, primary_key=True)
    product_name=models.CharField(max_length=50)
    type=models.CharField(max_length=50)
    price=models.DecimalField(max_digits=5, decimal_places=2)
    quantity=models.IntegerField(default=0)

    @property
    def in_stock(self)->bool:
        return self.quantity>0



    '''Checking for discounts'''
    def discount(self, discount_perc):
        return self.price* (1-discount_perc/100)
    '''Validation of price and quantity'''
    def clean(self):
        if self.price<0:
            raise ValidationError("price can not be negative")
        if self.quantity<0:
            raise ValidationError("Quantity can not be negative")


    def __str__(self):
        return (f'ID : {self.id},'
                f'Product_name: {self.product_name},'
                f'Type: {self.type},'
                f'Price : {self.price},'
                f'Quantity :{self.quantity}')
