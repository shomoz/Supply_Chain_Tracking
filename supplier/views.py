from django.shortcuts import render,redirect
from django.http import HttpResponse
from warehouse.models import Product
from customer.models import Customer
from supplier.models import Supplier

# Create your views here.
def get_supplier(request):
    if request.session.get("user_role") != "supplier":
        return None

    supplier_id = request.session.get("user_id")

    if supplier_id is None:
        request.session.flush()
        return None

    supplier = Supplier.objects.filter(pk=supplier_id).first()

    if supplier is None:
        request.session.flush()
        return None

    return supplier

def register_product(request):
    supplier = get_supplier(request)

    if supplier is None:
        return redirect("signIn")    
    return render(request,'register_product.html')

def submit_product(request):
    supplier = get_supplier(request)
    
    if supplier is None:
        return redirect("signIn") 

    #if (request.session.get('user_role')!='supplier'):
    #    return redirect("signIn")

    supplier_id=request.session.get("user_id")
    supplier=Supplier.objects.filter(pk=supplier_id).first()

    if(supplier is None):
        request.session.flush()
        return redirect("signIn")

    if request.method == 'POST':

        customer_name = request.POST.get('customer_name')
        customer_email = request.POST.get('customer_email')
        customer_phone_number = request.POST.get('customer_phone_number')
        customer_address = request.POST.get('customer_address')
        customer_city = request.POST.get('customer_city')
        customer_pin_code = request.POST.get('customer_pin_code')

        product_name = request.POST.get('product_name')
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')

        print(customer_email,customer_name)

        customer = Customer.objects.filter(
            name=customer_name,
            email=customer_email,
            phone_number=customer_phone_number,
            address=customer_address,
            city=customer_city,
            pin_code=customer_pin_code
        ).first()


        
        if customer:
            if (product_name and quantity and price):
                product = Product(
                    product_name=product_name,
                    customer=customer,
                    supplier=supplier,
                    quantity=quantity,
                    price=price,
                    status='Registered',
                )
                product.save()
                return HttpResponse("Product Registered Successfully")
            else:
                return HttpResponse("Please fill all the product fields")
        else:
            return HttpResponse("Customer details do not match. Please check your details.")

    return render(request, 'register_product.html')

