from django.contrib import admin
from customer.models import Customer
# Register your models here.

#admin.site.register(Customer)

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone_number', 'city', 'pin_code','address')
    search_fields = ('name', 'email', 'phone_number', 'city', 'pin_code','address')
    list_filter = ('city', 'pin_code')