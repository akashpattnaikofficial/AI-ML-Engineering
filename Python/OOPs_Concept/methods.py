# # # class Employee:

# # #     company = "Google"
# # #     num_of_employees = 0

# # #     def __init__(self, name, salary):
# # #         self.name = name
# # #         self.salary = salary
# # #         Employee.num_of_employees += 1

# # # emp1 = Employee("Alice", 50000)
# # # emp2 = Employee("Bob", 60000)
# # # emp3 = Employee("Charlie", 70000)

# # # print(f"Total number of employees: {Employee.num_of_employees}")


# # class Employee:
# #     raise_amount = 1.05

# #     def __init__(self, salary):
# #         self.salary = salary

# #     @classmethod
# #     def set_raise_amount(cls, new_raise_amount):
# #         cls.raise_amount = new_raise_amount

# #     def apply_raise(self):
# #         self.salary = int(self.salary * self.raise_amount)

# # emp1 = Employee(50000)
# # emp2 = Employee(40000)

# # Employee.set_raise_amount(1.10)

# # emp1.apply_raise()
# # emp2.apply_raise()

# # print(f"Employee 1 raise amount: {emp1.salary}")
# # print(f"Employee 2 raise amount: {emp2.salary}")


# class BankAccount:
#     bank_name = "SBI"

#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance

#     @classmethod
#     def change_bank_name(cls, new_bank_name):
#         cls.bank_name = new_bank_name

#     @staticmethod
#     def is_valid_amount(amount):
#         return amount > 0

# BankAccount.change_bank_name("HDFC")

# bankaccnt1 = BankAccount("Alice", 1000)
# bankaccnt2 = BankAccount("Bob", -2000)

# print(f"Bank Name: {BankAccount.bank_name}")
# print(BankAccount.is_valid_amount(bankaccnt1.balance))  # True
# print(BankAccount.is_valid_amount(bankaccnt2.balance))  # False


# class Student:
#      school_name = "DAV Public School"

#      def __init__(self, name, marks):
#           self.name = name
#           self.marks = marks

#      @staticmethod
#      def is_passed(marks):
#          return marks >= 40
#      @classmethod
#      def change_school_name(cls, new_school_name):
#          cls.school_name = new_school_name

# Student.change_school_name("Delhi Public School")
# stude1 = Student("Rahul", 75)
# stude2 = Student("Amit", 32)

# print(f"{stude1.name}: {'Passed' if Student.is_passed(stude1.marks) else 'Failed'}")
# print(f"{stude2.name}: {'Passed' if Student.is_passed(stude2.marks) else 'Failed'}")
# print(f"New School Name: {Student.school_name}")



class Shopping_Cart:
    discount_rate = 0.10

    def __init__(self, customer_name, total_amount):
        self.customer_name = customer_name
        self.total_amount = total_amount

    @classmethod
    def update_discount(cls, new_discount_rate):
        cls.discount_rate = new_discount_rate

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0

    def calculate_final_amount(self):
        if Shopping_Cart.is_valid_amount(self.total_amount):
            discount = self.total_amount * self.discount_rate
            final_amount = self.total_amount - discount
            return final_amount
        else:
            return "Invalid amount"


# Update discount to 20%
Shopping_Cart.update_discount(0.20)

# Create shopping cart objects
cus1 = Shopping_Cart("Rahul", 1000)
cus2 = Shopping_Cart("Amit", 2000)

# Display final amounts
print(f"{cus1.customer_name}'s final amount: {cus1.calculate_final_amount()}")
print(f"{cus2.customer_name}'s final amount: {cus2.calculate_final_amount()}")
