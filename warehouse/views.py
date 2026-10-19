from django.shortcuts import render, redirect
from warehouse.models import WareHouseManager, Product


def get_warehouse(request):
    if request.session.get("user_role") != "warehouse":
        return None

    warehouse_id = request.session.get("user_id")

    if warehouse_id is None:
        request.session.flush()
        return None

    warehouse = WareHouseManager.objects.filter(pk=warehouse_id).first()

    if warehouse is None:
        request.session.flush()
        return None

    return warehouse


def receive(request):
    warehouse = get_warehouse(request)

    if warehouse is None:
        return redirect("signIn")

    product = None
    error = None
    message = None

    if request.method == "POST":
        tracking_id = request.POST.get("tracking_id", "").strip()

        if not tracking_id:
            error = "Please enter a tracking ID."
        else:
            product = Product.objects.filter(
                tracking_id=tracking_id
            ).first()

            if product is None:
                error = "Product not found."

            elif product.status != "Registered":
                error = (
                    f"Cannot receive this product. "
                    f"Current status: {product.status}"
                )

            else:
                product.status = "Received"
                product.save(update_fields=["status"])
                message = "Product received successfully."

    return render(request, "warehouse/receive.html", {
        "product": product,
        "error": error,
        "message": message,
    })


def search(request):
    warehouse = get_warehouse(request)

    if warehouse is None:
        return redirect("signIn")

    product = None
    error = None

    if request.method == "POST":
        tracking_id = request.POST.get("tracking_id", "").strip()

        if not tracking_id:
            error = "Please enter a tracking ID."
        else:
            product = Product.objects.filter(
                tracking_id=tracking_id
            ).first()

            if product is None:
                error = "No product found with this tracking ID."

    return render(request, "warehouse/search.html", {
        "product": product,
        "error": error,
    })


def dispatch(request):
    warehouse = get_warehouse(request)

    if warehouse is None:
        return redirect("signIn")

    product = None
    error = None
    message = None

    if request.method == "POST":
        tracking_id = request.POST.get("tracking_id", "").strip()

        if not tracking_id:
            error = "Please enter a tracking ID."
        else:
            product = Product.objects.filter(
                tracking_id=tracking_id
            ).first()

            if product is None:
                error = "Product not found."

            #elif product.status != "Stored":
            #    error = (
            #       f"Product must be Stored before dispatch. "
            #       f"Current status: {product.status}"
            # )

            else:
                product.status = "Dispatched"
                product.save(update_fields=["status"])
                message = "Product dispatched successfully."

    return render(request, "warehouse/dispatch.html", {
        "product": product,
        "error": error,
        "message": message,
    })