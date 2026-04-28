# 1
class CarFuel:
    def __init__(self, model, fuel):
        self.model = model
        self.fuel = fuel

    def drive(self):
        return f"{self.model}  km yurildi, "

    def refuel(self):
        return f" Yoqilg‘i to‘ldirildi: {self.fuel}, "

student1 = CarFuel(10, input("kirit : "))
print(student1.drive())
print(student1.refuel())

# 2
class Password:
    def __init__(self, password):
        self.password = password

    def check_strength(self):
        if len(self.password) < 6:
            return "Zaif parol"
        else:
            return "Kuchli parol"

    def change(self, new_password):
        self.password = new_password
        return "Parol o‘zgartirildi"

p = Password("12345")
print(p.check_strength())

print(p.change("12345678"))

print(p.check_strength())



# 3
class LibraryBook:
    def __init__(self, title, is_available):
        self.title = title
        self.is_available = is_available

    def borrow(self):
        if self.title == "HTML" :
            return "kitob olingan"
        elif self.title == "JAVA":
            print("band")


    def return_book(self):
        if self.title == 'kitob':
            print("kitob qayatarili")

p = LibraryBook("HTML", "kitob")
print(p.borrow())
print(p.return_book())


# 4
class FoodOrder:
    def __init__(self, food, price, is_delivered=False):
        self.food = food
        self.price = price
        self.is_delivered = is_delivered

    def deliver(self):
        self.is_delivered = True
        print("Buyurtma yetkazildi")

    def status(self):
        if self.is_delivered:
            print("Buyurtma yetkazildi")
        else:
            print("Hali yetkazilmadi")



order1 = FoodOrder("Pizza", 50000)

order1.status()
order1.deliver()
order1.status()

# 5
class UserLogin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, input_password):
        if input_password == self.password:
            print("Xush kelibsiz")
        else:
            print("Parol xato")


# Test
user1 = UserLogin("admin", "1234")

user1.login("1234")
user1.login("1111")

