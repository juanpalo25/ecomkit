from django.urls import path
from .views import cart_detail, cart_add, cart_remove, cart_clear, cart_update

urlpatterns = [
    path("carrito/", cart_detail, name="cart_detail"),
    path("carrito/agregar/<int:product_id>/", cart_add, name="cart_add"),
    path("carrito/quitar/<int:product_id>/", cart_remove, name="cart_remove"),
    path("carrito/vaciar/", cart_clear, name="cart_clear"),
    path("carrito/actualizar/<int:product_id>/", cart_update, name="cart_update"),
]