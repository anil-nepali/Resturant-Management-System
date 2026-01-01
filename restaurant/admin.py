from django.contrib import admin

# Register your models here.
from .models import Category, Food, Table, Order, OrderItem

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display =['id','name']
@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'category']
    list_filter = ['category']  # filter by category
    search_fields = ['name', 'description']  # search by name or description
 

# --- Table Admin ---
@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ['id', 'number', 'capacity', 'available']
    list_filter = ['available', 'capacity']  # filter by availability or capacity
    list_editable = ['available']  # make availability editable directly


admin.site.register(Order)
admin.site.register(OrderItem)