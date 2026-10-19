from django.shortcuts import render, redirect
from customer.models import Customer
from warehouse.models import Product

def get_customer(request):
    if request.session.get("user_role")!= "customer":
        return None
    customer_id=request.session.get("user_id")
    if customer_id is None:
        request.session.flush()
        return None
    customer=Customer.objects.filter(pk=customer_id).first()
    if customer is None:
        request.session.flush()
        return None

    return customer


def search_product(request):
    # Auth check
    customer=get_customer(request)
    if customer is None:
        return redirect("signIn")

    customer_id = request.session.get("user_id")
    if customer_id is None:
        request.session.flush()
        return redirect("signIn")

    customer = Customer.objects.filter(pk=customer_id).first()
    if customer is None:
        request.session.flush()
        return redirect("signIn")

    product = None
    error = None
    searched = False

    if request.method == "POST":
        searched = True
        tracking_id = request.POST.get("Order_id", "").strip()

        if tracking_id:
            product = Product.objects.filter(
                tracking_id=tracking_id, customer_id=customer_id
            ).first()
            if product is None:
                error = "No product found with that tracking ID."
        else:
            error = "Please enter a tracking ID."

    return render(request, "search_product.html", {
        "customer": customer,
        "product": product,
        "error": error,
        "searched": searched,
    })