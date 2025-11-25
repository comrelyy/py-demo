from django.contrib import admin

# Register your models here.

from .models import Stock, CalculationIndicator, StockIndicator

admin.site.register(Stock)
admin.site.register(CalculationIndicator)
admin.site.register(StockIndicator)