from django.shortcuts import redirect, render, get_object_or_404
from apps.catalog.models import Product


def _get_cart(session):
    """
    Devuelve el carrito guardado en sesión.
    Estructura:
      session["cart"] = { "1": 2, "5": 1 }
    donde la clave es product_id (string) y el valor es quantity (int).
    """
    cart = session.get("cart")
    if cart is None:
        cart = {}
        session["cart"] = cart
    return cart


def cart_add(request, product_id):
    """
    Agrega 1 unidad del producto al carrito (sesión).
    Si ya estaba, incrementa cantidad.
    """
    product = get_object_or_404(Product, id=product_id, is_active=True)

    cart = _get_cart(request.session)
    key = str(product.id)
    cart[key] = cart.get(key, 0) + 1

    request.session.modified = True  # le dice a Django "guardá la sesión"
    return redirect("cart_detail")

def cart_update(request, product_id):
    """
    Actualiza la cantidad de un producto en el carrito.
    Viene por POST con un campo 'qty'.
    Si qty <= 0 => lo elimina del carrito.
    Si qty > stock => lo limita al stock disponible.
    """
    if request.method != "POST":
        return redirect("cart_detail")

    product = get_object_or_404(Product, id=product_id, is_active=True)

    try:
        qty = int(request.POST.get("qty", 1))
    except ValueError:
        qty = 1

    cart = _get_cart(request.session)
    key = str(product.id)

    if qty <= 0:
        cart.pop(key, None)
    else:
        # Validación simple de stock
        if qty > product.stock:
            qty = product.stock
        cart[key] = qty

    request.session.modified = True
    return redirect("cart_detail")

def cart_remove(request, product_id):
    cart = _get_cart(request.session)
    key = str(product_id)

    if key in cart:
        del cart[key]

    request.session.modified = True
    return redirect("cart_detail")


def cart_clear(request):
    request.session["cart"] = {}
    request.session.modified = True
    return redirect("cart_detail")

def cart_detail(request):
    """
    Muestra el contenido del carrito.
    Calcula subtotales y total.
    """
    cart = _get_cart(request.session)

    product_ids = [int(pid) for pid in cart.keys()]
    products = Product.objects.filter(id__in=product_ids, is_active=True)

    items = []
    total = 0

    for p in products:
        qty = cart.get(str(p.id), 0)
        subtotal = p.price * qty
        total += subtotal
        items.append({"product": p, "qty": qty, "subtotal": subtotal})

    return render(request, "storefront/cart_detail.html", {"items": items, "total": total})