# class Employee:

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def display_info(self):
#         print(f"Name: {self.name}, Salary: {self.salary}")

# class Developer(Employee):

#         def __init__(self,name,salary,programming_language):
#             super().__init__(name, salary)
#             self.programming_language = programming_language

#         def display_info(self):
#             super().display_info()
#             print(f"Programming Language: {self.programming_language}")

# dev1 = Developer("Alice", 50000, "Python")
# dev1.display_info()



# class Vehicle:
#     def __init__(self, brand, year):
#         self.brand = brand
#         self.year = year

#     def display_info(self):
#         print(f"Brand: {self.brand}, Year: {self.year}")

# class Car(Vehicle):
#     def __init__(self, brand, year, fuel_type):
#         super().__init__(brand, year)
#         self.fuel_type = fuel_type
#     def display_info(self):
#         super().display_info()
#         print(f"Fuel Type: {self.fuel_type}")

# class Bike(Vehicle):
#     def __init__(self, brand, year, engine_cc):
#         super().__init__(brand, year)
#         self.engine_cc = engine_cc

#     def display_info(self):
#         super().display_info()
#         print(f"Engine CC: {self.engine_cc}")

# car1 = Car("Toyota", 2024, "Petrol")
# bike1 = Bike("Yamaha", 2023, 150)

# print("Car Information:")
# car1.display_info()
# print("Bike Information:")
# bike1.display_info()



class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New Balance: {self.balance}")
        else:
            print("Invalid deposit amount.")

    def display_balance(self):
        print(f"Account Holder: {self.account_holder}, Balance: {self.balance}")


class SavingsAccount(BankAccount):

    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        print(f"Interest for {self.account_holder}: {interest}")


account1 = SavingsAccount("Rahul", 10000, 5)

account1.display_balance()
account1.calculate_interest()
account1.deposit(2000)
