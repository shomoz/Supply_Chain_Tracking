from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password,check_password
from .form import RegistrationForm,LoginForm
from customer.models import Customer
from warehouse.models import WareHouseManager
from supplier.models import Supplier
# Create your views here.

def signUp(request):
    form=RegistrationForm(request.POST or None)

    if (request.method=="POST" and form.is_valid()):
        data=form.cleaned_data
        role=data["role"]
        name=data["name"]
        email=data["email"]
        phone=data["phone_number"]
        add=data["address"]
        city=data["city"]
        pin=data["pin_code"]
        password=data["password"]
        password2=data["Confirm_Password"]


        if(Customer.objects.filter(email=email).exists() or WareHouseManager.objects.filter(email=email).exists() or Supplier.objects.filter(email=email).exists()):
            form.add_error("email","Email is already registered!!")
        elif(Customer.objects.filter(phone_number=phone).exists() or Supplier.objects.filter(phone_number=phone).exists() or WareHouseManager.objects.filter(phone_number=phone).exists()):
            form.add_error("phone_number","Phone Number already registered!!")
        else:
            if(password != password2):
                form.add_error(None,"Password didn't match")
            else:

                if (role=="customer"):
                    passHash=make_password(password)
                    Customer.objects.create(
                        name=name,
                        email=email,
                        phone_number=phone,
                        address=add,
                        city=city,
                        pin_code=pin,
                        password=passHash,
                    )
                    

                elif (role=="supplier"):
                    passHash=make_password(password)
                    Supplier.objects.create(
                        supplier_name=name,
                        email=email,
                        phone_number=phone,
                        address=add,
                        city=city,
                        pin_code=pin,
                        password=passHash,
                    )

                elif (role=="warehouse"):
                    passHash=make_password(password)
                    WareHouseManager.objects.create(
                        name=name,
                        email=email,
                        phone_number=phone,
                        address=add,
                        city=city,
                        pin_code=pin,
                        password=passHash,
                    )
                return redirect("signIn")   
    return render(request,"signUp.html",{"form": form})

def signIn(request):
    form=LoginForm(request.POST or None)

    if(request.method=="POST" and form.is_valid()):
        data=form.cleaned_data
        role=data["role"]
        name=data["name"]
        email=data["email"]
        phone=data["phone_number"]
        password=data["password"]
        if(role=="customer"):
            user=Customer.objects.filter(email=email).first()
            if (user and check_password(password,user.password)):
                request.session["user_id"]=user.pk
                request.session["user_role"]=role
                request.session["user_email"]=email
                return HttpResponse("Succesfull!!")
        elif (role=="supplier"):
            user = Supplier.objects.filter(email=email).first()
            if (user and check_password(password,user.password)):
                request.session["user_id"]=user.pk
                request.session["user_role"]=role
                request.session["user_email"]=email
                return render(request,"register_product.html")
        else:
            user = WareHouseManager.objects.filter(email=email).first()
            if (user and check_password(password,user.password)):
                request.session["user_id"]=user.pk
                request.session["user_role"]=role
                request.session["user_email"]=email
                return HttpResponse("Succesfull!!")
        form.add_error(None,"Invalid Credentials")
    return render(request,"signIn.html",{"form":form})

