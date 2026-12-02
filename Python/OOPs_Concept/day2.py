class Employee:
    raise_amount = 1.05  # Class variable for raise amount
    num_of_employees = 0  # Class variable to keep track of the number of employees
    def __init__(self, name, age, position, pay):
        self.name = name
        self.age = age
        self.position = position
        self.pay = pay
        Employee.num_of_employees += 1

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Position: {self.position}, Pay: {self.pay}")

    def pay_raise(self):
        self.pay *= self.raise_amount  # Increase pay by the class variable amount
        
    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount  # Update the class variable for raise amount

emp_1 = Employee("Alice", 30, "Developer", 50000)
emp_2 = Employee("Bob", 25, "Designer", 45000)

emp_1.display_info()
emp_2.display_info()

Employee.set_raise_amount(1.10)  # Update the class variable for raise amount
# Display updated info after pay raise
print(Employee.num_of_employees)