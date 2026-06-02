from django.db import models

# Create your models here.
from django.db import models

class Drink(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)  # e.g Beer, Soda, Juice
    buying_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class StockIn(models.Model):
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    supplier = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)
    received_by = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.drink.name} +{self.quantity}"


class StockOut(models.Model):
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    reason = models.CharField(max_length=200)  # broken, expired, staff usage
    date = models.DateTimeField(auto_now_add=True)
    recorded_by = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.drink.name} -{self.quantity}"
