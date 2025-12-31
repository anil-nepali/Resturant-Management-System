from django.contrib import admin

# Register your models here.
from .models import Category, Food, Table, Order, OrderItem

admin.site.register(Category)
admin.site.register(Food)
admin.site.register(Table)
admin.site.register(Order)
admin.site.register(OrderItem)