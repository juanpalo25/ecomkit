from decimal import Decimal
from apps.catalog.models import Product

CART_SESSION_KEY = "cart"

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_KEY)
        if cart is None:
            cart = self.session[CART_SESSION_KEY] = {}
        self.cart = cart

    def add(self, product_id: str, name: str, price: Decimal, qty: int = 1, override_qty: bool = False):
        product_id = str(product_id)

        if product_id not in self.cart:
            self.cart[product_id] = {"name": name, "price": str(price), "qty": 0}

        if override_qty:
            self.cart[product_id]["qty"] = int(qty)
        else:
            self.cart[product_id]["qty"] += int(qty)

        self.save()

    def remove(self, product_id: str):
        product_id = str(product_id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def clear(self):
        self.session[CART_SESSION_KEY] = {}
        self.cart = self.session[CART_SESSION_KEY]
        self.save()

    def save(self):
        self.session.modified = True

    def __iter__(self):
        from apps.catalog.models import Product  # lazy import

        for product_id, item in self.cart.items():
            product_id_str = str(product_id)

            # Formato viejo: {"12": 3}
            if isinstance(item, int):
                qty = int(item)
                product = Product.objects.get(id=product_id_str)
                price = Decimal(str(product.price))

                yield {
                    "product_id": product_id_str,
                    "name": product.name,
                    "price": price,
                    "qty": qty,
                    "total": price * qty,
                }
                continue

            # Formato nuevo
            price = Decimal(item["price"])
            qty = int(item["qty"])
            yield {
                "product_id": product_id_str,
                "name": item.get("name", ""),
                "price": price,
                "qty": qty,
                "total": price * qty,
            }

    def is_empty(self) -> bool:
        return len(self.cart) == 0

    def total(self) -> Decimal:
        return sum((item["total"] for item in self), Decimal("0"))