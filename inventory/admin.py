from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Drink, StockIn, StockOut

admin.site.register(Drink)
admin.site.register(StockIn)
admin.site.register(StockOut)
