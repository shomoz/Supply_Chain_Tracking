"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from accounts.views import signUp,signIn
from supplier.views import register_product, submit_product
from customer.views import search_product
from warehouse.views import receive,search,dispatch

urlpatterns = [
    path('', signIn, name='home'),
    path('admin/', admin.site.urls),
    path('signup/',signUp,name="signUp"),
    path('signin/',signIn,name='signIn'),
    path('register_product/', register_product, name='register_product'),
    path('submit_product/', submit_product, name='submit_product'),
    path('search_product/',search_product,name="search_product"),
    path("receive/", receive, name="receive"),
    path("search/", search, name="search"),
    path("dispatch/", dispatch, name="dispatch"),
]
