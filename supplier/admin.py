from django.contrib import admin
from .models import Supplier
# Register your models here.
@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('supplier_name', 'email', 'phone_number', 'city')
    search_fields = ('supplier_name', 'email', 'phone_number', 'city')
    list_filter = ('city', 'pin_code')