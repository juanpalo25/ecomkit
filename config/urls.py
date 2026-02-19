from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.catalog.urls")),
    path("", include("apps.cart.urls")),
    path('', include('apps.orders.urls')),
]