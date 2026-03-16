class Product:
    def __init__(self, id, name, price):
        self.id, self.name, self.price = id, name, price


class CartItem:
    def __init__(self, product, qty):
        self.product, self.qty = product, qty

    def subtotal(self):
        return self.product.price * self.qty


class Cart:
    def __init__(self):
        self.items = []
        self.discount = 0

    def add(self, product, qty):
        for i in self.items:
            if i.product.id == product.id:
                i.qty += qty
                return
        self.items.append(CartItem(product, qty))

    def remove(self, pid):
        self.items = [i for i in self.items if i.product.id != pid]

    def update(self, pid, qty):
        for i in self.items:
            if i.product.id == pid:
                i.qty = qty if qty > 0 else self.remove(pid)

    def total(self):
        return sum(i.subtotal() for i in self.items)

    def apply_discount(self, percent):
        self.discount = percent

    def __iter__(self):
        return iter(self.items)

    def print_invoice(self):
        for i in self:
            print(i.product.name, i.qty, i.subtotal())
        t = self.total()
        print("Tổng:", t)
        print("Giảm:", t * self.discount / 100)
        print("Phải trả:", t * (1 - self.discount / 100))



cart = Cart()
cart.add(Product(1, "Táo", 10000), 3)
cart.add(Product(2, "Cam", 15000), 2)
cart.apply_discount(10)
cart.print_invoice()
