# main.py
# Практикалық тапсырмалар 1–4

# 1. UserProfile класы
class UserProfile:
    def __init__(self, name, email, role):
        self.name = name
        self.email = email
        self.role = role

    def __str__(self):
        return f"{self.name} ({self.role}) - {self.email}"


# 2. Vector2D класы
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def add(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def scale(self, factor):
        return Vector2D(self.x * factor, self.y * factor)

    def __str__(self):
        return f"({self.x}, {self.y})"


# 3. FrozenInvoice класы (тек оқуға арналған)
class FrozenInvoice:
    def __init__(self, price, quantity):
        self._price = price
        self._quantity = quantity

    @property
    def price(self):
        return self._price

    @property
    def quantity(self):
        return self._quantity

    @property
    def total(self):
        return self._price * self._quantity


# ------------------- Тексеру бөлімі -------------------

# 1-ші тапсырма
print("1. UserProfile мысалы:")
user = UserProfile("Aruzhan", "aruzhan@mail.com", "admin")
print(user)

updated_user = UserProfile("Aruzhan", "aru.new@mail.com", "moderator")
print("Жаңартылған:", updated_user)
print()

# 2-ші тапсырма
print("2. Vector2D мысалы:")
v1 = Vector2D(2, 3)
v2 = Vector2D(1, 5)
sum_vec = v1.add(v2)
scaled_vec = v1.scale(2)
print("Қосу:", sum_vec)
print("Масштабтау:", scaled_vec)
print()

# 3-ші тапсырма
print("3. FrozenInvoice мысалы:")
invoice = FrozenInvoice(1200, 3)
print("Баға:", invoice.price)
print("Саны:", invoice.quantity)
print("Жалпы:", invoice.total)


print("Код сәтті жаңартылды!")
