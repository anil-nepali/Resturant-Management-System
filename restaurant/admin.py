from django.contrib import admin

# Register your models here.
from .models import Category, MenuItem, Table, Order, OrderItem, Payment

admin.site.register(Category)
admin.site.register(MenuItem)
admin.site.register(Table)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Payment)