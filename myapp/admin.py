from django.contrib import admin
from myapp.models import *

# Register your models here.
@admin.register(Category)
class DisplayCategories(admin.ModelAdmin):
    list_display = ["name", "desc", "CategoryImage", "timestamp"]

@admin.register(Product)
class DisplayProducts(admin.ModelAdmin):
    list_display = ["name", "category", "price", "ProductImage", "qty", "desc", "timestamp"]
