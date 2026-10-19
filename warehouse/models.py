from django.db import models
from customer.models import Customer
from supplier.models import Supplier
import uuid

# Create your models here.
class WareHouseManager(models.Model):
    name = models.CharField(max_length=30,unique=True)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=10,unique=True)
    address = models.TextField(max_length=100,)
    city = models.CharField(max_length=15)
    pin_code = models.CharField(max_length=10)
    password=models.CharField(max_length=128)

    def __str__(self):
        return self.name


def generate_product_id():
    return "PRD-" + uuid.uuid4().hex[:12].upper()
class Product(models.Model):
    status={
        'Registered':'Registered',
        'Received':'Received',
        'Stored':'Stored',
        'Dispatched':'Dispatched',
        'Transit':'Transit',
        'Delivered':'Delivered'
    }

    product_id=models.CharField(max_length=20,primary_key=True,default=generate_product_id,editable=False)
    product_name=models.CharField(max_length=30)
    supplier=models.ForeignKey(Supplier, on_delete=models.PROTECT)
    customer=models.ForeignKey(Customer, on_delete=models.PROTECT)
    quantity=models.IntegerField(default=1)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    tracking_id=models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
    status=models.CharField(max_length=20,choices=status.items())
    received_date=models.DateField(auto_now_add=True)
    dispatched_date=models.DateField(null=True,blank=True)


    def __str__(self):
        return f"({self.product_id}) {self.product_name}"


  