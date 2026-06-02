from django.db import models
from inventory.models import Drink
from django.contrib.auth.models import User

class Sale(models.Model):
    drink = models.ForeignKey(Drink, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True)

    date = models.DateTimeField(auto_now_add=True)
    recorded_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def save(self, *args, **kwargs):

        # 🚨 STEP 1: Check stock first
        if self.quantity > self.drink.stock_quantity:
            raise ValueError("Not enough stock available")

        # 💰 STEP 2: Auto set price from Drink model
        self.unit_price = self.drink.selling_price

        # 💸 STEP 3: Calculate total
        self.total_price = self.quantity * self.unit_price

        # 📉 STEP 4: Reduce stock safely
        self.drink.stock_quantity -= self.quantity
        self.drink.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.drink.name} - {self.quantity}"