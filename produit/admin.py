from django.contrib import admin
from django.contrib.admin import ModelAdmin
from .models import Product
# admin.site.register(Product)
@admin.register(Product)
class ProductAdmin(ModelAdmin):
    fields = ('name', 'descrition', 'price' ,'image')



