class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"


class Order:
    def __init__(self, order_id, amount):
        self.order_id = order_id
        self.amount = amount

    def __str__(self):
        return f"Заказ №{self.order_id}"

    def __repr__(self):
        return f"Order(order_id={self.order_id!r}, amount={self.amount!r})"


class Transaction:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __str__(self):
        return f"Транзакция на сумму {float(self.amount):.2f} {self.currency}"


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"


v1 = Vector(1, 2)
v2 = Vector(3, 4)
# v3 = v1 + 1
v3 = v1 + v2
print(v3)
# repr(v3)
print(repr(v3))
