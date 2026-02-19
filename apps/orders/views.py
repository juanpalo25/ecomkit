from django.shortcuts import render, redirect
from django.db import transaction

from .forms import CheckoutForm
from .models import Order, OrderItem
from apps.cart.cart import Cart
from apps.catalog.models import Product


def checkout(request):
    cart = Cart(request)

    if cart.is_empty():
        return render(request, "orders/checkout.html", {
            "form": CheckoutForm(),
            "cart_empty": True,
        })

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                # Total desde el carrito
                order_total = cart.total()

                # Crear Order
                order = Order.objects.create(
                    customer_name=form.cleaned_data["name"],
                    customer_email=form.cleaned_data["email"],
                    shipping_address=form.cleaned_data["address"],
                    total=order_total,
                    status="pending",
                )

                # Crear OrderItems congelando precio
                for item in cart:
                    product = Product.objects.get(id=item["product_id"])

                    unit_price = item["price"]
                    quantity = item["qty"]
                    line_total = unit_price * quantity

                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        unit_price=unit_price,
                        quantity=quantity,
                        line_total=line_total,
                    )

                # Vaciar carrito
                cart.clear()

            return redirect("orders:checkout_success", order_id=order.id)
    else:
        form = CheckoutForm()

    return render(request, "orders/checkout.html", {
        "form": form,
        "cart_empty": False,
        "cart_total": cart.total(),
    })


def checkout_success(request, order_id: int):
    order = Order.objects.prefetch_related("items").get(id=order_id)
    return render(request, "orders/checkout_success.html", {"order": order})