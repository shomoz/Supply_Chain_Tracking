from django.contrib import admin
from warehouse.models import WareHouseManager,Product
# Register your models here.

#admin.site.register(WareHouseManager)
#admin.site.register(Product)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_id', 'product_name','tracking_id','supplier','customer','quantity','price','status','received_date','dispatched_date')
    search_fields = ('product_name','product_id')
    list_filter = ('status', 'received_date', 'dispatched_date', 'customer')

@admin.register(WareHouseManager)
class WareHouseManagerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone_number', 'city', 'pin_code')
    search_fields = ('name', 'email', 'phone_number', 'city', 'pin_code')
    list_filter = ('name', 'email','city')